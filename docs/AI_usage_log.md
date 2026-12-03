# AI Usage Log

**Project:** PetGuard AI | ITAI 1378  
**Tool:** ChatGPT

AI supported planning, implementation, troubleshooting, evaluation and communication. The following records describe the assistance and resulting project decisions.

| # | Activity | AI assistance | What was retained or changed |
|---:|---|---|---|
| 1 | Blueprint | Reviewed feasibility and proposed a detection pipeline. | Retained restricted area monitoring and a fixed camera scope. |
| 2 | Model selection | Helped interpret YOLOv8n and YOLOv8s comparison results. | Selected YOLOv8s for higher measured recall; retained the unmet recall targets and latency tradeoff. |
| 3 | Spatial reasoning | Suggested separate geometry for floor and furniture occupancy. | Used bottom center and bounding box overlap rules instead of one universal rule. |
| 4 | Temporal logic | Reviewed alert confirmation and duplicate event risks. | Retained consecutive frame confirmation and clarified scene occupancy rather than individual tracking. |
| 5 | Evaluation design | Identified bias from labeling annotated predictions. | Used original frames with polygon overlays for review. |
| 6 | Metrics | Assisted with confusion matrices, aggregate metrics and runtime comparisons. | Used saved evaluation records and distinguished detector recall from spatial agreement. |
| 7 | Coding assistance and troubleshooting | Provided Python code examples, assisted with debugging, and suggested implementation improvements for reference and technical review. |

## Learning and accountability

The main lesson is to evaluate the application decision separately from model performance. Spatial geometry and temporal logic introduce their own limitations, and reproducible evidence matters more than confidence scores alone.

AI contributed code suggestions, analysis and documentation. The team is responsible for verifying the implementation, reviewing labels and explaining submitted work. Event accuracy and proposed production capabilities are not presented as validated results.
