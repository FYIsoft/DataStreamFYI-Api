// DataStream FYI Client SDK - JavaScript Quickstart Example

const { DataStreamService } = require('../src/index');

async function quickstartExample() {
  // Initialize the service
  const service = new DataStreamService({
    baseUrl: 'https://api.datastream.fyi',
    apiKey: 'your-api-key',
    tenantId: 'your-tenant-id'
  });

  try {
    console.log('=== DataStream FYI SDK Quickstart Example ===\n');

    // 1. Get calendar periods for 2024
    console.log('1. Fetching Calendar Periods for 2024...');
    const periods = await service.getCalendarPeriods({
      Expression: 'PeriodYear eq 2024',
      Sort: 'PeriodNumber asc',
      PageSize: 5
    });
    
    console.log(`Found ${periods.TotalCount} periods (showing first ${periods.Items.length}):`);
    periods.Items.forEach(period => {
      console.log(`   - ${period.PeriodDescription}: ${period.PeriodStartDate} to ${period.PeriodEndDate}`);
    });
    console.log('');

    // 2. Get ledger books
    console.log('2. Fetching Ledger Books...');
    const books = await service.getLedgerBooks({
      PageSize: 3
    });
    
    console.log(`Found ${books.TotalCount} ledger books (showing first ${books.Items.length}):`);
    books.Items.forEach(book => {
      console.log(`   - ${book.LedgerBookCode}: ${book.LedgerBookName}`);
    });
    console.log('');

    // 3. Get natural accounts with specific fields
    console.log('3. Fetching Natural Accounts (specific fields only)...');
    const accounts = await service.getNaturalAccounts({
      Fields: 'NaturalAccountCode,NaturalAccountName,AccountType',
      PageSize: 5
    });
    
    console.log(`Found ${accounts.TotalCount} natural accounts (showing first ${accounts.Items.length}):`);
    accounts.Items.forEach(account => {
      console.log(`   - ${account.NaturalAccountCode}: ${account.NaturalAccountName} (${account.AccountType})`);
    });
    console.log('');

    // 4. Get balances with filtering
    console.log('4. Fetching Balances (Amount > 1000)...');
    const balances = await service.getBalances({
      Expression: 'Amount gt 1000',
      Sort: 'Amount desc',
      PageSize: 3
    });
    
    console.log(`Found ${balances.TotalCount} balances > 1000 (showing first ${balances.Items.length}):`);
    balances.Items.forEach(balance => {
      console.log(`   - ${balance.FullGlAccount}: ${balance.CurrencyCode} ${balance.Amount?.toLocaleString()}`);
    });
    console.log('');

    // 5. Get environments
    console.log('5. Fetching Environments...');
    const environments = await service.getEnvironments();
    
    console.log(`Found ${environments.TotalCount} environments:`);
    environments.Items.forEach(env => {
      console.log(`   - ${env.EnvironmentCode}: ${env.EnvironmentName}`);
    });
    console.log('');

    // 6. Demonstrate pagination
    console.log('6. Pagination Example - Page 2 of Companies...');
    const companies = await service.getLedgerCompanies({
      PageNumber: 2,
      PageSize: 2
    });
    
    console.log(`Page ${companies.PageNumber} of ${companies.TotalPages} (${companies.TotalCount} total):`);
    console.log(`Has Previous: ${companies.HasPreviousPage}, Has Next: ${companies.HasNextPage}`);
    companies.Items.forEach(company => {
      console.log(`   - ${company.CompanyCode}: ${company.CompanyName}`);
    });
    console.log('');

    // 7. Get all items using auto-pagination
    console.log('7. Auto-Pagination Example - All Environments...');
    const allEnvironments = await service.getAll(
      service.getEnvironments
    );
    
    console.log(`Retrieved ALL ${allEnvironments.length} environments using auto-pagination:`);
    allEnvironments.forEach((env, index) => {
      console.log(`   ${index + 1}. ${env.EnvironmentCode}: ${env.EnvironmentName}`);
    });

    console.log('\n=== Quickstart Example Complete ===');

  } catch (error) {
    console.error('Error occurred:', error.message);
    if (error.status) {
      console.error('Status Code:', error.status);
    }
    if (error.details) {
      console.error('Details:', error.details);
    }
  }
}

// Run the example
if (require.main === module) {
  quickstartExample();
}

module.exports = quickstartExample;