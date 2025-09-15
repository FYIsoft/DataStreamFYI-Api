// DataStream FYI Client SDK for JavaScript/TypeScript
const axios = require('axios');

class DataStreamException extends Error {
  constructor(message, status, details) {
    super(message);
    this.name = 'DataStreamException';
    this.status = status;
    this.details = details;
  }
}

class DataStreamClient {
  constructor(config) {
    this.baseUrl = config.baseUrl.replace(/\/$/, '') + '/';
    this.apiKey = config.apiKey;
    this.tenantId = config.tenantId;
    this.timeout = config.timeout || 30000;

    // Create axios instance
    this.httpClient = axios.create({
      baseURL: this.baseUrl,
      timeout: this.timeout,
      headers: {
        'x-api-key': this.apiKey,
        'x-api-tenantid': this.tenantId,
        'Accept': 'application/json',
        'Content-Type': 'application/json'
      }
    });
  }

  async get(endpoint, options = null) {
    const url = this._buildUrl(endpoint, options);
    
    try {
      const response = await this.httpClient.get(url);
      return response.data || { Items: [], PageNumber: 1, PageSize: 0, TotalCount: 0, TotalPages: 0, HasPreviousPage: false, HasNextPage: false };
    } catch (error) {
      if (error.response) {
        // Server responded with error status
        const details = error.response.data ? JSON.stringify(error.response.data) : null;
        throw new DataStreamException(
          `API request failed: ${error.response.status}`,
          error.response.status,
          details
        );
      } else if (error.request) {
        // Network error
        throw new DataStreamException('Network error: No response received', null, error.message);
      } else {
        // Request setup error
        throw new DataStreamException('Request error', null, error.message);
      }
    }
  }

  _buildUrl(endpoint, options) {
    let url = `api/${endpoint}`;
    
    if (!options) {
      return url;
    }

    const queryParams = [];
    
    if (options.Expression) {
      queryParams.push(`Expression=${encodeURIComponent(options.Expression)}`);
    }
    
    if (options.Sort) {
      queryParams.push(`Sort=${encodeURIComponent(options.Sort)}`);
    }
    
    if (options.PageNumber !== undefined && options.PageNumber !== null) {
      queryParams.push(`PageNumber=${options.PageNumber}`);
    }
    
    if (options.PageSize !== undefined && options.PageSize !== null) {
      queryParams.push(`PageSize=${options.PageSize}`);
    }
    
    if (options.Fields) {
      queryParams.push(`Fields=${encodeURIComponent(options.Fields)}`);
    }
    
    if (options.Expand) {
      queryParams.push(`Expand=${encodeURIComponent(options.Expand)}`);
    }
    
    if (queryParams.length > 0) {
      url += '?' + queryParams.join('&');
    }
    
    return url;
  }

  dispose() {
    // Cleanup if needed - axios doesn't require explicit cleanup
  }
}

class DataStreamService {
  constructor(configOrClient) {
    if (configOrClient instanceof DataStreamClient) {
      this.client = configOrClient;
    } else {
      this.client = new DataStreamClient(configOrClient);
    }
  }

  // Calendar Periods
  async getCalendarPeriods(options = null) {
    return await this.client.get('calendar-periods', options);
  }

  // Ledger Books
  async getLedgerBooks(options = null) {
    return await this.client.get('ledger-books', options);
  }

  // Balances
  async getBalances(options = null) {
    return await this.client.get('balances', options);
  }

  // Natural Accounts
  async getNaturalAccounts(options = null) {
    return await this.client.get('natural-accounts', options);
  }

  // Full Accounts
  async getFullAccounts(options = null) {
    return await this.client.get('full-accounts', options);
  }

  // Environments
  async getEnvironments(options = null) {
    return await this.client.get('environments', options);
  }

  // Ledger Companies
  async getLedgerCompanies(options = null) {
    return await this.client.get('ledger-companies', options);
  }

  // Report Roll Ups
  async getReportRollUps(options = null) {
    return await this.client.get('report-roll-ups', options);
  }

  // Reporting Segments
  async getReportingSegments(options = null) {
    return await this.client.get('reporting-segments', options);
  }

  // Account Segments
  async getAccountSegments(options = null) {
    return await this.client.get('account-segments', options);
  }

  // Account Segment Structures
  async getAccountSegmentStructures(options = null) {
    return await this.client.get('account-segment-structures', options);
  }

  // Journal Details
  async getJournalDetails(options = null) {
    return await this.client.get('journal-details', options);
  }

  // Helper method to get all pages automatically
  async getAll(getMethod, baseOptions = null) {
    const allItems = [];
    const options = baseOptions ? { ...baseOptions } : {};
    options.PageNumber = 1;
    options.PageSize = options.PageSize || 1000;

    let result;
    do {
      result = await getMethod.call(this, options);
      allItems.push(...result.Items);
      options.PageNumber++;
    } while (result.HasNextPage);

    return allItems;
  }
}

// CommonJS exports
module.exports = {
  DataStreamClient,
  DataStreamService,
  DataStreamException
};

// ES6 exports (for module environments)
if (typeof module !== 'undefined' && module.exports) {
  module.exports.default = DataStreamService;
}