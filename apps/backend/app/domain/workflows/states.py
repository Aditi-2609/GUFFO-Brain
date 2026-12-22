
from enum import StrEnum


class WorkflowStatus(StrEnum):
    RECEIVED = "received"
    CLASSIFYING = "classifying"
    ROUTING = "routing"
    EXECUTING = "executing"
    WAITING_FOR_CUSTOMER = "waiting_for_customer"
    WAITING_FOR_TOOL = "waiting_for_tool"
    ESCALATED = "escalated"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
