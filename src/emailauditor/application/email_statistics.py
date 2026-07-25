from __future__ import annotations
from emailauditor.application.email_validator import ValidationResult

class EmailStatistics:
    @staticmethod
    def summary(results:list[ValidationResult])->dict[str,int]:
        total=len(results)
        valid=sum(r.valid for r in results)
        return {"total":total,"valid":valid,"invalid":total-valid}
