from __future__ import annotations
from emailauditor.application.domain_statistics import DomainStatistics

class DomainReportBuilder:
    @staticmethod
    def build(results):
        return DomainStatistics.top(results)
