// DataStream FYI Client SDK - TypeScript Example

import { 
  DataStreamService, 
  DataStreamClient,
  QueryOptions, 
  PagedResult, 
  CalendarPeriod, 
  Balance,
  NaturalAccount,
  DataStreamException 
} from '../src/index';

class DataStreamExamples {
  private service: DataStreamService;

  constructor(baseUrl: string, apiKey: string, tenantId: string) {
    this.service = new DataStreamService({
      baseUrl,
      apiKey,
      tenantId,
      timeout: 45000 // 45 second timeout
    });
  }

  // Example 1: Basic typed query
  async getCalendarPeriodsTyped(): Promise<CalendarPeriod[]> {
    console.log('=== TypeScript Example: Calendar Periods ===');
    
    const options: QueryOptions = {
      Expression: 'PeriodYear eq 2024',
      Sort: 'PeriodNumber asc',
      PageSize: 10
    };

    try {
      const result: PagedResult<CalendarPeriod> = await this.service.getCalendarPeriods(options);
      
      console.log(`Total Periods: ${result.TotalCount}`);
      console.log(`Page ${result.PageNumber} of ${result.TotalPages}`);
      
      result.Items.forEach((period: CalendarPeriod) => {
        console.log(`- Period ${period.PeriodNumber}: ${period.PeriodDescription}`);
        console.log(`  Start: ${period.PeriodStartDate}, End: ${period.PeriodEndDate}`);
      });

      return result.Items;
    } catch (error) {
      this.handleError('getCalendarPeriodsTyped', error);
      return [];
    }
  }

  // Example 2: Generic method with type safety
  async getFilteredData<T>(
    method: (options?: QueryOptions) => Promise<PagedResult<T>>,
    filterExpression: string,
    sortOrder: string = '',
    pageSize: number = 50
  ): Promise<T[]> {
    const options: QueryOptions = {
      Expression: filterExpression,
      PageSize: pageSize
    };

    if (sortOrder) {
      options.Sort = sortOrder;
    }

    try {
      const result = await method.call(this.service, options);
      return result.Items;
    } catch (error) {
      this.handleError('getFilteredData', error);
      return [];
    }
  }

  // Example 3: Complex balance analysis
  async analyzeBalances(): Promise<void> {
    console.log('\n=== TypeScript Example: Balance Analysis ===');

    try {
      // Get high-value balances
      const highValueBalances: Balance[] = await this.getFilteredData(
        this.service.getBalances,
        'Amount gt 10000 and CurrencyCode eq "USD"',
        'Amount desc',
        20
      );

      if (highValueBalances.length === 0) {
        console.log('No high-value balances found');
        return;
      }

      // Analyze the data
      const totalAmount = highValueBalances.reduce((sum, balance) => {
        return sum + (balance.Amount || 0);
      }, 0);

      const avgAmount = totalAmount / highValueBalances.length;

      console.log(`High-Value Balance Analysis:`);
      console.log(`- Count: ${highValueBalances.length}`);
      console.log(`- Total Amount: $${totalAmount.toLocaleString()}`);
      console.log(`- Average Amount: $${avgAmount.toLocaleString()}`);
      console.log('\nTop 5 Balances:');

      highValueBalances.slice(0, 5).forEach((balance: Balance, index: number) => {
        console.log(`${index + 1}. ${balance.FullGlAccount}: $${balance.Amount?.toLocaleString()}`);
      });

    } catch (error) {
      this.handleError('analyzeBalances', error);
    }
  }

  // Example 4: Account hierarchy with related data
  async buildAccountHierarchy(): Promise<void> {
    console.log('\n=== TypeScript Example: Account Hierarchy ===');

    try {
      // Get natural accounts by type
      const assetAccounts = await this.getFilteredData(
        this.service.getNaturalAccounts,
        'AccountType eq "Asset"',
        'NaturalAccountCode asc'
      );

      const liabilityAccounts = await this.getFilteredData(
        this.service.getNaturalAccounts,
        'AccountType eq "Liability"',
        'NaturalAccountCode asc'
      );

      console.log(`Account Summary:`);
      console.log(`- Asset Accounts: ${assetAccounts.length}`);
      console.log(`- Liability Accounts: ${liabilityAccounts.length}`);

      // Show sample accounts
      console.log('\nSample Asset Accounts:');
      assetAccounts.slice(0, 3).forEach((account: NaturalAccount) => {
        console.log(`- ${account.NaturalAccountCode}: ${account.NaturalAccountName}`);
      });

      console.log('\nSample Liability Accounts:');
      liabilityAccounts.slice(0, 3).forEach((account: NaturalAccount) => {
        console.log(`- ${account.NaturalAccountCode}: ${account.NaturalAccountName}`);
      });

    } catch (error) {
      this.handleError('buildAccountHierarchy', error);
    }
  }

  // Example 5: Auto-pagination with type safety
  async getAllDataTyped(): Promise<void> {
    console.log('\n=== TypeScript Example: Auto-Pagination ===');

    try {
      // Get all environments using auto-pagination
      const allEnvironments = await this.service.getAll(
        this.service.getEnvironments,
        { Sort: 'EnvironmentCode asc' }
      );

      console.log(`Retrieved all ${allEnvironments.length} environments:`);
      allEnvironments.forEach((env, index) => {
        console.log(`${index + 1}. ${env.EnvironmentCode}: ${env.EnvironmentName}`);
      });

    } catch (error) {
      this.handleError('getAllDataTyped', error);
    }
  }

  // Example 6: Direct client usage with custom configuration
  async useDirectClient(): Promise<void> {
    console.log('\n=== TypeScript Example: Direct Client Usage ===');

    const client = new DataStreamClient({
      baseUrl: 'https://api.datastream.fyi',
      apiKey: 'your-api-key',
      tenantId: 'your-tenant-id',
      timeout: 60000 // 1 minute timeout
    });

    try {
      const result: PagedResult<any> = await client.get('ledger-companies', {
        PageSize: 3,
        Fields: 'CompanyCode,CompanyName'
      });

      console.log('Direct client result:');
      result.Items.forEach((company: any) => {
        console.log(`- ${company.CompanyCode}: ${company.CompanyName}`);
      });

    } catch (error) {
      this.handleError('useDirectClient', error);
    } finally {
      client.dispose();
    }
  }

  // Error handling helper
  private handleError(methodName: string, error: any): void {
    console.error(`\nError in ${methodName}:`);
    
    if (error instanceof DataStreamException) {
      console.error(`- Message: ${error.message}`);
      if (error.status) {
        console.error(`- Status: ${error.status}`);
      }
      if (error.details) {
        console.error(`- Details: ${error.details}`);
      }
    } else {
      console.error(`- Unexpected error: ${error.message}`);
    }
  }

  // Run all examples
  async runAllExamples(): Promise<void> {
    console.log('🚀 Starting TypeScript DataStream FYI SDK Examples\n');

    await this.getCalendarPeriodsTyped();
    await this.analyzeBalances();
    await this.buildAccountHierarchy();
    await this.getAllDataTyped();
    await this.useDirectClient();

    console.log('\n✅ All TypeScript examples completed!');
  }
}

// Example usage
async function runTypescriptExamples(): Promise<void> {
  const examples = new DataStreamExamples(
    'https://api.datastream.fyi',
    'your-api-key',
    'your-tenant-id'
  );

  await examples.runAllExamples();
}

// Export for use in other modules
export default DataStreamExamples;
export { runTypescriptExamples };

// Run if this file is executed directly
if (require.main === module) {
  runTypescriptExamples().catch(console.error);
}