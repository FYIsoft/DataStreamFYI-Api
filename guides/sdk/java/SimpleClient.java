import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.LinkedHashMap;
import java.util.Map;

public class SimpleClient {
    public static void main(String[] args) throws IOException, InterruptedException {
        // Minimal, no dependencies. Requires Java 11+ (HttpClient).
        String baseUrl = getenvOr("DATASTREAMFYI_BASE_URL", "http://localhost:5000");
        String apiKey = getenvOr("DATASTREAMFYI_API_KEY", null);
        String tenantId = getenvOr("DATASTREAMFYI_TENANT_ID", null);

        if (apiKey == null || tenantId == null) {
            System.err.println("Missing DATASTREAMFYI_API_KEY or DATASTREAMFYI_TENANT_ID environment variables.");
            System.err.println("You can also pass args: <endpoint balances|reporting-segments> [expression] [pageSize]");
        }

        String endpoint = (args.length >= 1) ? args[0] : "balances";
        String expression = (args.length >= 2) ? args[1] : "periodYear eq 2025 and periodNumber eq 6";
        int pageSize = (args.length >= 3) ? parseIntOr(args[2], 500) : 500;

        if (!endpoint.equals("balances") && !endpoint.equals("reporting-segments")) {
            System.err.println("Unknown endpoint: " + endpoint);
            System.err.println("Use 'balances' or 'reporting-segments'");
            return;
        }

        System.out.printf("Endpoint=%s, PageSize=%d, Expression=%s%n", endpoint, pageSize, expression);
        fetchPaged(baseUrl, apiKey, tenantId, endpoint, expression, pageSize);
    }

    static void fetchPaged(String baseUrl, String apiKey, String tenantId, String endpoint, String expression, int pageSize) throws IOException, InterruptedException {
        HttpClient client = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(10)).build();
        int pageNumber = 1;
        boolean more;
        do {
            String url = buildUrl(baseUrl, endpoint, expression, pageNumber, pageSize, null, null, null, null);
            System.out.println("GET " + url);

            HttpRequest request = HttpRequest.newBuilder()
                    .uri(URI.create(url))
                    .header("x-api-key", apiKey)
                    .header("x-api-tenantid", tenantId)
                    .header("Accept", "application/json")
                    .GET()
                    .build();

            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            System.out.println("Status: " + response.statusCode());
            String body = response.body();
            System.out.println("Body:\n" + body);

            if (response.statusCode() / 100 != 2) {
                System.err.println("Stopping due to non-2xx status");
                return;
            }

            // Naive detection of paging flag without JSON libs
            more = body != null && (body.contains("\"hasNextPage\":true") || body.contains("\"HasNextPage\":true"));
            pageNumber++;
        } while (more);
    }

    static String buildUrl(String baseUrl, String endpoint, String expression, Integer pageNumber, Integer pageSize, String sort, String fields, String expand, Map<String, String> extra) {
        StringBuilder sb = new StringBuilder();
        sb.append(rtrim(baseUrl, '/')).append("/api/").append(endpoint);

        Map<String, String> q = new LinkedHashMap<>();
        if (expression != null && !expression.isBlank()) q.put("Expression", expression);
        if (sort != null && !sort.isBlank()) q.put("Sort", sort);
        if (pageNumber != null) q.put("PageNumber", String.valueOf(pageNumber));
        if (pageSize != null) q.put("PageSize", String.valueOf(pageSize));
        if (fields != null && !fields.isBlank()) q.put("Fields", fields);
        if (expand != null && !expand.isBlank()) q.put("Expand", expand);
        if (extra != null) q.putAll(extra);

        if (!q.isEmpty()) {
            sb.append('?');
            boolean first = true;
            for (Map.Entry<String, String> e : q.entrySet()) {
                if (!first) sb.append('&');
                first = false;
                sb.append(e.getKey()).append('=').append(URLEncoder.encode(e.getValue(), StandardCharsets.UTF_8));
            }
        }
        return sb.toString();
    }

    private static String getenvOr(String name, String fallback) {
        String v = System.getenv(name);
        return (v != null && !v.isBlank()) ? v : fallback;
    }

    private static int parseIntOr(String s, int fallback) {
        try { return Integer.parseInt(s); } catch (Exception ex) { return fallback; }
    }

    private static String rtrim(String s, char c) {
        int end = s.length();
        while (end > 0 && s.charAt(end - 1) == c) end--;
        return (end == s.length()) ? s : s.substring(0, end);
    }
}
