# Failure analysis

| Run | Observation | Engineering implication |
| :--- | :--- | :--- |
| 1dcc1b569fe5 | Frames 136 and 194 disagree with tentative paw contact labels | Bottom center is an approximation; boundary ambiguity and missed detections require review. |
| 5d0653c6ce00 | All 50 labels positive; polygon covers most of frame | Sustained occupancy control, not boundary discrimination. |
| 9af9a8ed549e | Frame 133 reports a cat outside the zone | Suspected false detection did not trigger a spatial violation. Verify original frame. |
| f5fd2edf9790 | Frames 6, 7 and 14 contain extra detections | Possible class confusion or duplicate boxes; scene alert remained stable. |
| f5fd2edf9790 | Initial cat overlap precedes full seat occupancy | Projected overlap cannot establish physical support. |
| f8e36061e29e | 37/50 exact pet counts, 50/50 spatial decisions | Scene monitoring tolerates some object count errors. |

Annotated screenshots are in [images](../images/). They show recorded predictions, not independent ground truth. The two mixed floor disagreements are the only sampled spatial errors. Four single class controls inflate the pooled agreement relative to the harder mixed test. CPU throughput is approximately 1.16 FPS. Event accuracy remains pending full footage annotation.
