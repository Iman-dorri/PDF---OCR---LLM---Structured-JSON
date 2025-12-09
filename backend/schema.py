from typing import List, Optional, Literal, Dict, Any
from pydantic import BaseModel, ConfigDict

class Issuer(BaseModel):
    model_config = ConfigDict(extra="ignore")  # ignore unknown keys from LLM
    asxCode: Optional[str] = None
    name: Optional[str] = None
    abn: Optional[str] = None
    industry: Optional[str] = None
    country: Optional[str] = "AU"

class FilingMeta(BaseModel):
    model_config = ConfigDict(extra="ignore")
    filingId: Optional[str] = None
    formCode: Optional[str] = None
    filingType: Optional[Literal["DIRECTOR_INTEREST", "SUBSTANTIAL_HOLDER"]]
    filingSubType: Optional[str] = None
    lodgementDateTime: Optional[str] = None
    effectiveDate: Optional[str] = None
    announcementTitle: Optional[str] = None
    source: Optional[str] = "ASX"
    sourceDocumentUrl: Optional[str] = None
    isAmendment: Optional[bool] = None
    currency: Optional[str] = "AUD"

class Director(BaseModel):
    model_config = ConfigDict(extra="ignore")
    fullName: Optional[str] = None
    role: Optional[str] = None

class PriorHolding(BaseModel):
    model_config = ConfigDict(extra="ignore")
    totalSecurities: Optional[int] = None
    relevantInterestDescription: Optional[str] = None

class DirectorTransaction(BaseModel):
    model_config = ConfigDict(extra="ignore")
    lineId: Optional[int] = None
    tradeDate: Optional[str] = None
    settlementDate: Optional[str] = None
    transactionType: Optional[str] = None
    direction: Optional[str] = None
    securityClass: Optional[str] = None
    securityDescription: Optional[str] = None
    registeredHolder: Optional[str] = None
    quantityChange: Optional[int] = None
    pricePerSecurity: Optional[float] = None
    value: Optional[float] = None
    holdingAfter: Optional[int] = None

class DirectorHoldingAfter(BaseModel):
    model_config = ConfigDict(extra="ignore")
    totalSecurities: Optional[int] = None
    relevantInterestDescription: Optional[str] = None

class ClosedPeriodInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")
    occurredDuringClosedPeriod: Optional[bool] = None
    periodWrittenClearanceRequired: Optional[bool] = None
    priorWrittenClearanceGranted: Optional[bool] = None
    clearanceDate: Optional[str] = None

class DirectorInterest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    formCode: Optional[str] = None
    director: Optional[Director] = None
    priorHolding: Optional[PriorHolding] = None
    transactions: List[DirectorTransaction] = []
    holdingAfter: Optional[DirectorHoldingAfter] = None
    closedPeriodInfo: Optional[ClosedPeriodInfo] = None

class Holder(BaseModel):
    name: Optional[str]
    acnOrArsn: Optional[str]
    address: Optional[str]

class HoldingVotes(BaseModel):
    totalVotes: Optional[int]
    votingPowerPercent: Optional[float]

class ChangeDetails(BaseModel):
    changeDate: Optional[str]
    changeReason: Optional[str]
    netChangeInVotes: Optional[int]
    netChangeInVoringPowerPercent: Optional[float]

class Associate(BaseModel):
    name: Optional[str]
    acnOrArsn: Optional[str]
    natureOfAssociation: Optional[str]

class RelevantInterest(BaseModel):
    classOfSecurities: Optional[str]
    registeredHolderName: Optional[str]
    previousVotes:Optional[int]
    currentVotes:Optional[int]
    relevantInterestType:Optional[str]
    considerationPerSecurity:Optional[float]

class SubstanceHolder(BaseModel):
    formCode: Optional[str]
    holder: Optional[Holder]
    previousNoticeDate: Optional[str]
    previousHolding: Optional[HoldingVotes]
    currentHolding: Optional[HoldingVotes]
    changeDetails: Optional[ChangeDetails]
    associate: Optional[Associate] = []
    relevantInterest: Optional[RelevantInterest]

class Filing(BaseModel):
    model_config = ConfigDict(extra="ignore")
    symbol: Optional[str] = None
    issuer: Optional[Issuer] = None
    filingMeta: Optional[FilingMeta] = None
    # directorInterest: Optional[DirectorInterest] = None
    # substanceHolder: Optional[SubstanceHolder] = None
    directorInterest: Optional[Dict[str, Any]] = None
    substantialHolder: Optional[Dict[str, Any]] = None

class MasterFillingEnvelope(BaseModel):
    model_config = ConfigDict(extra="ignore")
    exchange: str = "ASX"
    symbolCount: int
    filingCount: int
    filingData: List[Filing]
