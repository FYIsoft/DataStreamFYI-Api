// DataStream FYI Client SDK - Usage Examples
// This file shows various ways to use the SDK

// === CommonJS Usage ===
const { DataStreamService, DataStreamClient, DataStreamException } = require('../src/index');

// === ES Module Usage (uncomment to use) ===
// import { DataStreamService, DataStreamClient, DataStreamException } from '../src/index.mjs';
// import DataStreamService from '../src/index.mjs'; // Default import

// Configuration object
const config = {
  baseUrl: 'https://api.datastream.fyi',
  apiKey: 'your-api-key',
  tenantId: 'your-tenant-id',
  timeout: 30000  // Optional: 30 second timeout
};

// === Example 1: Basic Service Usage ===
async function basicUsage() {
  console.log('=== Basic Usage Example ===');
  
  const service = new DataStreamService(config);
  
  try {
    // Simple query - get first 5 calendar periods
    const periods = await service.getCalendarPeriods({
      PageSize: 5,
      Sort: 'PeriodNumber asc'
    });
    
    console.log(`Found ${periods.TotalCount} periods total`);
    console.log('First 5 periods:');
    periods.Items.forEach((period, index) => {
      console.log(`  ${index + 1}. ${period.PeriodDescription} (${period.PeriodStartDate})`);
    });
    
  } catch (error) {
    console.error('Error:', error.message);
  }
}

// === Example 2: Advanced Filtering ===
async function advancedFiltering() {
  console.log('\n=== Advanced Filtering Example ===');
  
  const service = new DataStreamService(config);
  
  try {
    // Complex filter with multiple conditions
    const balances = await service.getBalances({
      Expression: 'Amount gt 10000 and CurrencyCode eq "USD" and PeriodYear eq 2024',
      Sort: 'Amount desc, FullGlAccount asc',
      PageSize: 10,
      Fields: 'FullGlAccount,Amount,CurrencyCode,PeriodYear,PeriodNumber'
    });
    
    console.log(`Found ${balances.TotalCount} high-value USD balances in 2024`);
    console.log('Top 10 balances:');
    
    balances.Items.forEach((balance, index) => {
      const amount = balance.Amount ? `$${balance.Amount.toLocaleString()}` : 'N/A';
      console.log(`  ${index + 1}. ${balance.FullGlAccount}: ${amount}`);
    });
    
  } catch (error) {
    if (error instanceof DataStreamException) {
      console.error(`API Error (${error.status}): ${error.message}`);
      if (error.details) {
        console.error('Details:', error.details);
      }
    } else {
      console.error('Unexpected error:', error.message);
    }
  }
}

// === Example 3: Pagination Handling ===
async function paginationExample() {
  console.log('\n=== Pagination Example ===');
  
  const service = new DataStreamService(config);
  
  try {
    console.log('Manual Pagination:');
    
    // Get first page
    let currentPage = 1;
    const pageSize = 5;
    
    while (currentPage <= 3) { // Just show first 3 pages
      const companies = await service.getLedgerCompanies({
        PageNumber: currentPage,
        PageSize: pageSize
      });
      
      console.log(`\nPage ${currentPage} of ${companies.TotalPages} (${companies.TotalCount} total):`);
      companies.Items.forEach((company, index) => {
        console.log(`  ${index + 1}. ${company.CompanyCode}: ${company.CompanyName}`);
      });
      
      if (!companies.HasNextPage || currentPage >= 3) break;
      currentPage++;
    }
    
  } catch (error) {
    console.error('Pagination error:', error.message);
  }
}

// === Example 4: Auto-Pagination ===
async function autoPaginationExample() {
  console.log('\n=== Auto-Pagination Example ===');
  
  const service = new DataStreamService(config);
  
  try {
    // Get ALL environments using auto-pagination
    console.log('Fetching all environments...');
    const allEnvironments = await service.getAll(
      service.getEnvironments,
      { Sort: 'EnvironmentCode asc' }
    );
    
    console.log(`Retrieved ALL ${allEnvironments.length} environments:`);
    allEnvironments.forEach((env, index) => {
      console.log(`  ${index + 1}. ${env.EnvironmentCode}: ${env.EnvironmentName}`);
    });
    
  } catch (error) {
    console.error('Auto-pagination error:', error.message);
  }
}

// === Example 5: Direct Client Usage ===
async function directClientExample() {
  console.log('\n=== Direct Client Usage Example ===');
  
  const client = new DataStreamClient(config);
  
  try {
    // Use client directly for custom endpoints or more control
    const result = await client.get('natural-accounts', {
      Expression: 'AccountType eq "Asset"',
      Fields: 'NaturalAccountCode,NaturalAccountName,AccountType',
      Sort: 'NaturalAccountCode asc',
      PageSize: 5
    });
    
    console.log(`Found ${result.TotalCount} asset accounts (showing first ${result.Items.length}):`);
    result.Items.forEach((account, index) => {
      console.log(`  ${index + 1}. ${account.NaturalAccountCode}: ${account.NaturalAccountName}`);
    });
    
  } catch (error) {
    console.error('Direct client error:', error.message);
  } finally {
    // Clean up
    client.dispose();
  }
}

// === Example 6: Multiple Service Instances ===
async function multipleServiceExample() {
  console.log('\n=== Multiple Service Instances Example ===');
  
  // Different configurations for different environments
  const prodService = new DataStreamService({
    baseUrl: 'https://api.datastream.fyi',
    apiKey: 'prod-api-key',
    tenantId: 'prod-tenant'
  });
  
  const devService = new DataStreamService({
    baseUrl: 'https://dev-api.datastream.fyi',
    apiKey: 'dev-api-key',
    tenantId: 'dev-tenant',
    timeout: 45000  // Longer timeout for dev
  });
  
  console.log('Production and development services created');
  console.log('(Note: This is just an example - actual calls would require valid credentials)');
}

// === Example 7: Error Handling Patterns ===
async function errorHandlingExample() {
  console.log('\n=== Error Handling Example ===');
  
  const service = new DataStreamService({
    baseUrl: 'https://api.datastream.fyi',
    apiKey: 'invalid-key',  // Intentionally invalid
    tenantId: 'invalid-tenant'
  });
  
  try {
    await service.getCalendarPeriods();
  } catch (error) {
    if (error instanceof DataStreamException) {
      console.log('Caught DataStreamException:');
      console.log(`  Message: ${error.message}`);
      console.log(`  Status: ${error.status || 'Unknown'}`);
      console.log(`  Details: ${error.details || 'None'}`);
    } else {
      console.log('Caught unexpected error:');
      console.log(`  Type: ${error.constructor.name}`);
      console.log(`  Message: ${error.message}`);
    }
  }
}

// === Example 8: Async Iterator Pattern ===
async function* paginatedResults(service, getMethod, options = {}) {
  let pageNumber = 1;
  const pageSize = options.PageSize || 100;
  
  while (true) {
    const result = await getMethod.call(service, {
      ...options,
      PageNumber: pageNumber,
      PageSize: pageSize
    });
    
    // Yield each item individually
    for (const item of result.Items) {
      yield item;
    }
    
    // Stop if no more pages
    if (!result.HasNextPage) break;
    pageNumber++;
  }
}

async function asyncIteratorExample() {
  console.log('\n=== Async Iterator Example ===');
  
  const service = new DataStreamService(config);
  
  try {
    console.log('Processing ledger books one by one:');
    let count = 0;
    
    // Process items one at a time without loading all into memory
    for await (const book of paginatedResults(service, service.getLedgerBooks, { Sort: 'LedgerBookCode asc' })) {
      console.log(`  ${++count}. ${book.LedgerBookCode}: ${book.LedgerBookName}`);
      
      // Stop after first 5 for demo
      if (count >= 5) break;
    }
    
  } catch (error) {
    console.error('Async iterator error:', error.message);
  }
}

// === Main Function to Run All Examples ===
async function runAllExamples() {
  console.log('🚀 DataStream FYI SDK - Usage Examples\n');
  console.log('Note: These examples use placeholder credentials. Replace with your actual API credentials.\n');
  
  // Run examples (most will fail with placeholder credentials, but show usage patterns)
  await basicUsage();
  await advancedFiltering();
  await paginationExample();
  await autoPaginationExample();
  await directClientExample();
  await multipleServiceExample();
  await errorHandlingExample();
  await asyncIteratorExample();
  
  console.log('\n✅ All examples completed!');
  console.log('\nTo use this SDK with real data:');
  console.log('1. Replace the placeholder credentials with your actual API key and tenant ID');
  console.log('2. Ensure your API endpoint is accessible');
  console.log('3. Run the examples again to see real data');
}

// Export functions for use in other modules
module.exports = {
  basicUsage,
  advancedFiltering,
  paginationExample,
  autoPaginationExample,
  directClientExample,
  errorHandlingExample,
  runAllExamples
};

// Run all examples if this file is executed directly
if (require.main === module) {
  runAllExamples().catch(console.error);
}