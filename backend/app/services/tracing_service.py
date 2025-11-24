from ..models.schemas import TraceResponse, TraceSpan


class TracingService:
    @staticmethod
    def recent_traces() -> TraceResponse:
        spans = [
            TraceSpan(
                span_id="root-1",
                parent_id=None,
                name="HTTP POST /analysis/analyze",
                duration_ms=120.5,
                service="analysis-service",
                attributes={"http.status_code": 200, "code.files": 42},
            ),
            TraceSpan(
                span_id="child-1",
                parent_id="root-1",
                name="scan_repository",
                duration_ms=80.2,
                service="analysis-service",
                attributes={"files": 42},
            ),
            TraceSpan(
                span_id="child-2",
                parent_id="root-1",
                name="build_graph",
                duration_ms=30.1,
                service="graph-service",
                attributes={"edges": 128},
            ),
        ]
        return TraceResponse(traces=spans)
