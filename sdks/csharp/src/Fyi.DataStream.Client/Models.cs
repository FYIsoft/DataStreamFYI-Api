namespace Fyi.DataStream.Client;

public class CalendarPeriod
{
    public string EnvironmentId { get; set; } = string.Empty;
    public int CalendarId { get; set; }
    public string CalendarCode { get; set; } = string.Empty;
    public int PeriodYear { get; set; }
    public int PeriodNumber { get; set; }
    public int PeriodUnit { get; set; }
    public string PeriodType { get; set; } = string.Empty;
    public DateTime PeriodStartDate { get; set; }
    public DateTime PeriodEndDate { get; set; }
    public int QuarterNumber { get; set; }
    public string? SourceCalendarId { get; set; }
    public string PeriodTypeDescription { get; set; } = string.Empty;
    public string PeriodDescription { get; set; } = string.Empty;
}

public class LedgerBook
{
    public string EnvironmentId { get; set; } = string.Empty;
    public int BookId { get; set; }
    public string CurrencyCode { get; set; } = string.Empty;
    public int CurrencyType { get; set; }
    public string BookCode { get; set; } = string.Empty;
    public int BalanceType { get; set; }
    public string CurrencyTypeDescription { get; set; } = string.Empty;
    public string BalanceTypeDescription { get; set; } = string.Empty;
}

public class Balance
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string BookCode { get; set; } = string.Empty;
    public string FullGlAccount { get; set; } = string.Empty;
    public string CompanyCode { get; set; } = string.Empty;
    public string GlAccount { get; set; } = string.Empty;
    public string? Segment1 { get; set; }
    public string? Segment2 { get; set; }
    public string? Segment3 { get; set; }
    public string? Segment4 { get; set; }
    public string? Segment5 { get; set; }
    public string? Segment6 { get; set; }
    public string? Segment7 { get; set; }
    public string? Segment8 { get; set; }
    public string? Segment9 { get; set; }
    public string? Segment10 { get; set; }
    public string? Segment11 { get; set; }
    public string? Segment12 { get; set; }
    public decimal? Amount { get; set; }
    public decimal? AmountWithSign { get; set; }
    public DateTime? GlEffectiveDate { get; set; }
    public string JournalNumber { get; set; } = string.Empty;
    public string? JournalDescription { get; set; }
    public int? LineNumber { get; set; }
    public string? LineDescription { get; set; }
    public decimal? Quantity { get; set; }
    public string CurrencyCode { get; set; } = string.Empty;
    public string JournalCode { get; set; } = string.Empty;
    public string? Reference01 { get; set; }
    public string? Reference02 { get; set; }
    public string? Reference03 { get; set; }
    public int? AccountType { get; set; }
    public int? CalendarId { get; set; }
    public string CalendarCode { get; set; } = string.Empty;
    public int? PeriodYear { get; set; }
    public int? PeriodNumber { get; set; }
    public int? PeriodQuarter { get; set; }
    public string AccountTypeDescription { get; set; } = string.Empty;
    public string AccountCategory { get; set; } = string.Empty;
}

public class NaturalAccount
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string NaturalAccountCode { get; set; } = string.Empty;
    public string? NaturalAccountName { get; set; }
    public string? NaturalAccountDescription { get; set; }
    public int? AccountType { get; set; }
    public string? AccountTypeDescription { get; set; }
    public string? AccountCategory { get; set; }
}

public class FullAccount
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string FullAccountCode { get; set; } = string.Empty;
    public string? FullAccountName { get; set; }
    public string? FullAccountDescription { get; set; }
    public string CompanyCode { get; set; } = string.Empty;
    public string NaturalAccountCode { get; set; } = string.Empty;
    public string? Segment1 { get; set; }
    public string? Segment2 { get; set; }
    public string? Segment3 { get; set; }
    public string? Segment4 { get; set; }
    public string? Segment5 { get; set; }
    public string? Segment6 { get; set; }
    public string? Segment7 { get; set; }
    public string? Segment8 { get; set; }
    public string? Segment9 { get; set; }
    public string? Segment10 { get; set; }
    public string? Segment11 { get; set; }
    public string? Segment12 { get; set; }
}

public class Environment
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string EnvironmentName { get; set; } = string.Empty;
    public string? EnvironmentDescription { get; set; }
    public bool IsActive { get; set; }
}

public class LedgerCompany
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string CompanyCode { get; set; } = string.Empty;
    public string? CompanyName { get; set; }
    public string? CompanyDescription { get; set; }
    public bool IsActive { get; set; }
}

public class ReportRollUp
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string RollUpCode { get; set; } = string.Empty;
    public string? RollUpName { get; set; }
    public string? RollUpDescription { get; set; }
    public string? ParentRollUpCode { get; set; }
    public int Level { get; set; }
}

public class ReportingSegment
{
    public string EnvironmentId { get; set; } = string.Empty;
    public int SegmentNumber { get; set; }
    public string SegmentCode { get; set; } = string.Empty;
    public string? SegmentName { get; set; }
    public string? SegmentDescription { get; set; }
}

public class AccountSegment
{
    public string EnvironmentId { get; set; } = string.Empty;
    public int SegmentNumber { get; set; }
    public string SegmentCode { get; set; } = string.Empty;
    public string? SegmentName { get; set; }
    public string? SegmentDescription { get; set; }
    public string? ParentSegmentCode { get; set; }
}

public class AccountSegmentStructure
{
    public string EnvironmentId { get; set; } = string.Empty;
    public int SegmentNumber { get; set; }
    public string SegmentName { get; set; } = string.Empty;
    public string? SegmentDescription { get; set; }
    public int SegmentLength { get; set; }
    public bool IsRequired { get; set; }
}

public class JournalDetail
{
    public string EnvironmentId { get; set; } = string.Empty;
    public string JournalNumber { get; set; } = string.Empty;
    public int LineNumber { get; set; }
    public string BookCode { get; set; } = string.Empty;
    public string FullGlAccount { get; set; } = string.Empty;
    public decimal Amount { get; set; }
    public string? Description { get; set; }
    public DateTime? PostingDate { get; set; }
    public string? Reference { get; set; }
}