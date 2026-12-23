-- =============================================
-- CHECK: CLEANED DATASET IMPORTED SUCCESSFULLY
-- =============================================

USE cell2cell_retention;
GO

-- 1. Total rows
SELECT COUNT(*) AS Total_Rows
FROM dbo.Staging_Cell2Cell_Cleaned;

-- 2. Total columns
SELECT COUNT(*) AS Total_Columns
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Staging_Cell2Cell_Cleaned';



--============================================================
-- CREATE DIMENSION AND FACT TABLES + DATA LOADING
--============================================================

DROP TABLE IF EXISTS dbo.Fact_CustomerRetention;
DROP TABLE IF EXISTS dbo.Dim_Handset;
DROP TABLE IF EXISTS dbo.Dim_ServiceArea;
DROP TABLE IF EXISTS dbo.Dim_Customer;
GO

-- 1. DIM CUSTOMER
SELECT
    CustomerID, AgeHH1, AgeHH2, ChildrenInHH,
    TruckOwner, RVOwner, Homeownership,
    BuysViaMailOrder, RespondsToMailOffers,
    OptOutMailings, NonUSTravel, OwnsComputer,
    HasCreditCard, NewCellphoneUser, NotNewCellphoneUser,
    ReferralsMadeBySubscriber, IncomeGroup,
    OwnsMotorcycle, AdjustmentsToCreditRating,
    CreditRating, PrizmCode, Occupation, MaritalStatus,
    AgeHH1_WasMissing, AgeHH2_WasMissing
INTO dbo.Dim_Customer
FROM dbo.Staging_Cell2Cell_Cleaned;
GO

-- 2. DIM SERVICE AREA
SELECT DISTINCT
    ServiceArea
INTO dbo.Dim_ServiceArea
FROM dbo.Staging_Cell2Cell_Cleaned;
GO

-- 3. DIM HANDSET
SELECT
    ROW_NUMBER() OVER (ORDER BY Handsets, HandsetModels,
        HandsetRefurbished, HandsetWebCapable, HandsetPrice,
        Handsets_WasMissing, HandsetModels_WasMissing,
        HandsetPrice_WasMissing) AS HandsetKey,
    Handsets, HandsetModels, HandsetRefurbished,
    HandsetWebCapable, HandsetPrice,
    Handsets_WasMissing, HandsetModels_WasMissing,
    HandsetPrice_WasMissing
INTO dbo.Dim_Handset
FROM
(
    SELECT DISTINCT
        Handsets, HandsetModels, HandsetRefurbished,
        HandsetWebCapable, HandsetPrice,
        Handsets_WasMissing, HandsetModels_WasMissing,
        HandsetPrice_WasMissing
    FROM dbo.Staging_Cell2Cell_Cleaned
) AS H;
GO

-- 4. FACT CUSTOMER RETENTION
SELECT
    CustomerID, ServiceArea, HandsetKey = NULL,
    Churn, MonthlyRevenue, MonthlyMinutes,
    TotalRecurringCharge, DirectorAssistedCalls,
    AverageMinutes, RoamingCalls, PercChangeMinutes,
    PercChangeRevenues, DroppedCalls, BlockedCalls,
    UnansweredCalls, CustomerCareCalls, ThreewayCalls,
    ReceivedCalls, OutboundCalls, InboundCalls,
    PeakCallsInOut, OffPeakCallsInOut, DroppedBlockedCalls,
    CallForwardingCalls, CallWaitingCalls, MonthsInService,
    UniqueSubs, ActiveSubs, CurrentEquipmentDays,
    RetentionCalls, RetentionOffersAccepted,
    MadeCallToRetentionTeam, MonthlyRevenue_WasMissing,
    MonthlyMinutes_WasMissing, TotalRecurringCharge_WasMissing,
    DirectorAssistedCalls_WasMissing, AverageMinutes_WasMissing,
    RoamingCalls_WasMissing, PercChangeMinutes_WasMissing,
    PercChangeRevenues_WasMissing, CurrentEquipmentDays_WasMissing
INTO dbo.Fact_CustomerRetention
FROM dbo.Staging_Cell2Cell_Cleaned;
GO
