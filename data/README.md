# PetGuard AI Data Documentation

## Evaluation design

Detector performance and application decisions are evaluated separately. No custom detector training or fine-tuning was performed. YOLOv8n is the baseline; YOLOv8s is the final detector using pretrained COCO weights.

| Source | Size | Purpose |
|---|---:|---|
| [COCO 2017 validation](https://cocodataset.org/#download) | 50 images | Pet detection in diverse scenes |
| [Oxford-IIIT Pet](https://www.robots.ox.ac.uk/~vgg/data/pets/) | 100 images | Detection across pet appearances and breeds |
| Five video scenarios | 250 reviewed frames | Restricted area decisions |

The four Midterm sample images are feasibility examples, not formal accuracy evidence.

## Video evaluation

| Run ID | Scenario | Processed | SAFE | VIOLATION |
|---|---|---:|---:|---:|
| 1dcc1b569fe5 | Mixed floor | 319 | 40 | 10 |
| 5d0653c6ce00 | Dog on sofa | 330 | 0 | 50 |
| 9af9a8ed549e | Human only | 196 | 50 | 0 |
| f5fd2edf9790 | Cat on chair | 223 | 0 | 50 |
| f8e36061e29e | Multiple pets | 432 | 0 | 50 |
| **Total** | | **1,500** | **90** | **160** |

## Sampling and annotation

1. Select 50 evenly distributed frame IDs per video using NumPy.
2. Decode original footage with OpenCV, resize to the configured dimensions and overlay only the restricted polygon.
3. Prepare AI assisted draft labels and review expected pet counts and spatial status.
4. Match reviewed labels to saved predictions using run IDs, frame IDs and source SHA256 hashes.

The review workflow is implemented in [review_frames.py](../scripts/review_frames.py). Floor labels use approximate ground contact; furniture labels use projected occupancy. Neither establishes physical contact in three dimensions.

## Repository evidence

| Location | Contents |
|---|---|
| `manifests/` | Dataset references |
| `reviews/` | Sampled images and review manifests |
| `zone_labels_reviewed_*.csv` | Reviewed spatial labels |
| `../results/runs/` | Frame predictions, events and configuration |
| `../results/metrics/` | Evaluation reports |

## Limitations

The 250 reviewed frames are correlated observations from five videos, not independent scenes. Four scenarios contain only one expected class. False violation rate is undefined when no SAFE samples exist; violation recall is undefined when no VIOLATION samples exist.

AI assisted annotations are not independently human generated ground truth. Full event interval validation remains pending. Source media is subject to its original licensing and redistribution conditions.
