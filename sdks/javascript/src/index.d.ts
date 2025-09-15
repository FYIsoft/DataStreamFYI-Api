// TypeScript definitions for DataStream FYI Client SDK

export interface QueryOptions {
  Expression?: string;
  Sort?: string;
  PageNumber?: number;
  PageSize?: number;
  Fields?: string;
  Expand?: string;
}

export interface PagedResult<T> {
  Items: T[];
  PageNumber: number;
  PageSize: number;
  TotalCount: number;
  TotalPages: number;
  HasPreviousPage: boolean;
  HasNextPage: boolean;
}

export interface DataStreamClientConfig {
  baseUrl: string;
  apiKey: string;
  tenantId: string;
  timeout?: number;
}

export interface DataStreamError {
  message: string;
  status?: number;
  details?: string;
}

export class DataStreamException extends Error {
  status?: number;
  details?: string;
  
  constructor(message: string, status?: number, details?: string);
}

export class DataStreamClient {
  constructor(config: DataStreamClientConfig);
  
  get<T>(endpoint: string, options?: QueryOptions): Promise<PagedResult<T>>;
  
  dispose(): void;
}

export class DataStreamService {
  constructor(config: DataStreamClientConfig);
  constructor(client: DataStreamClient);
  
  // Calendar Periods
  getCalendarPeriods(options?: QueryOptions): Promise<PagedResult<CalendarPeriod>>;
  
  // Ledger Books
  getLedgerBooks(options?: QueryOptions): Promise<PagedResult<LedgerBook>>;
  
  // Balances
  getBalances(options?: QueryOptions): Promise<PagedResult<Balance>>;
  
  // Natural Accounts
  getNaturalAccounts(options?: QueryOptions): Promise<PagedResult<NaturalAccount>>;
  
  // Full Accounts
  getFullAccounts(options?: QueryOptions): Promise<PagedResult<FullAccount>>;
  
  // Environments
  getEnvironments(options?: QueryOptions): Promise<PagedResult<Environment>>;
  
  // Ledger Companies
  getLedgerCompanies(options?: QueryOptions): Promise<PagedResult<LedgerCompany>>;
  
  // Report Roll Ups
  getReportRollUps(options?: QueryOptions): Promise<PagedResult<ReportRollUp>>;
  
  // Reporting Segments
  getReportingSegments(options?: QueryOptions): Promise<PagedResult<ReportingSegment>>;
  
  // Account Segments
  getAccountSegments(options?: QueryOptions): Promise<PagedResult<AccountSegment>>;
  
  // Account Segment Structures
  getAccountSegmentStructures(options?: QueryOptions): Promise<PagedResult<AccountSegmentStructure>>;
  
  // Journal Details
  getJournalDetails(options?: QueryOptions): Promise<PagedResult<JournalDetail>>;
  
  // Helper to get all pages
  getAll<T>(
    getMethod: (options?: QueryOptions) => Promise<PagedResult<T>>,
    baseOptions?: QueryOptions
  ): Promise<T[]>;
}

// Data Models (basic structure - extend as needed)
export interface CalendarPeriod {
  PeriodId?: number;
  PeriodYear?: number;
  PeriodNumber?: number;
  PeriodDescription?: string;
  PeriodStartDate?: string;
  PeriodEndDate?: string;
}

export interface LedgerBook {
  LedgerBookId?: number;
  LedgerBookCode?: string;
  LedgerBookName?: string;
  Description?: string;
}

export interface Balance {
  BalanceId?: number;
  FullGlAccount?: string;
  Amount?: number;
  CurrencyCode?: string;
  PeriodYear?: number;
  PeriodNumber?: number;
}

export interface NaturalAccount {
  NaturalAccountId?: number;
  NaturalAccountCode?: string;
  NaturalAccountName?: string;
  AccountType?: string;
  Description?: string;
}

export interface FullAccount {
  FullAccountId?: number;
  FullGlAccount?: string;
  AccountDescription?: string;
  NaturalAccountCode?: string;
}

export interface Environment {
  EnvironmentId?: number;
  EnvironmentCode?: string;
  EnvironmentName?: string;
  Description?: string;
}

export interface LedgerCompany {
  LedgerCompanyId?: number;
  CompanyCode?: string;
  CompanyName?: string;
  Description?: string;
}

export interface ReportRollUp {
  ReportRollUpId?: number;
  RollUpCode?: string;
  RollUpName?: string;
  Description?: string;
}

export interface ReportingSegment {
  ReportingSegmentId?: number;
  SegmentCode?: string;
  SegmentName?: string;
  Description?: string;
}

export interface AccountSegment {
  AccountSegmentId?: number;
  SegmentCode?: string;
  SegmentValue?: string;
  SegmentDescription?: string;
}

export interface AccountSegmentStructure {
  AccountSegmentStructureId?: number;
  StructureCode?: string;
  StructureName?: string;
  SegmentPosition?: number;
  Description?: string;
}

export interface JournalDetail {
  JournalDetailId?: number;
  JournalNumber?: string;
  LineNumber?: number;
  PostingDate?: string;
  Amount?: number;
  Description?: string;
  FullGlAccount?: string;
}

// Export default for convenience
export default DataStreamService;