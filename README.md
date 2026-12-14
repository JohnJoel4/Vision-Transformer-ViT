# Vision Transformer (ViT)

[**View Experiment Gist**](https://gist.github.com/JohnJoel4/5f3cbe07c2a366e4a38e83eccbf2a354)

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/Vision-Transformer-ViT/blob/main/notebooks/VisionTransformer_Experiment.ipynb)

## Overview

Splits an image into patches and uses a transformer encoder to predict an ImageNet class.

- **Task:** Transformer-based image classification
- **Pretrained checkpoint:** `google/vit-base-patch16-224`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/Vision-Transformer-ViT/blob/main/notebooks/VisionTransformer_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Preliminary three-model comparison (one shared image)

The following author-recorded outputs come from the same golden-retriever sample image run through three pretrained ImageNet classifiers.

| Rank | ResNet-50 | Score | MobileNetV2 | Score | Vision Transformer | Score |
|---:|---|---:|---|---:|---|---:|
| 1 | Golden retriever | 44.347% | Golden retriever | 37.279% | Golden retriever | 85.264% |
| 2 | Flat-coated retriever | 1.716% | Labrador retriever | 5.398% | Labrador retriever | 12.840% |
| 3 | Tennis ball | 0.979% | Saluki | 3.668% | Tennis ball | 0.297% |
| 4 | Labrador retriever | 0.677% | Cocker spaniel | 1.693% | Flat-coated retriever | 0.155% |
| 5 | Irish setter | 0.552% | Irish setter | 1.669% | Sussex spaniel | 0.094% |

All three models ranked **golden retriever** first for this sample. ViT assigned the golden-retriever class a score of 85.264% in this run: 40.917 percentage points above ResNet-50 and 47.985 points above MobileNetV2.

**Interpretation:** These are softmax scores for one image, not measured accuracy or calibrated probabilities. Scores from different architectures are not necessarily directly comparable as confidence measures. This single example does not establish which model is more accurate overall. A larger labeled test set is needed for top-1/top-5 accuracy, and controlled repeated runs are needed for latency comparisons.

## Limitations

This checkpoint is trained for ImageNet-1K classification and expects natural images close to its training distribution.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible pretrained-inference workflow. A preliminary, author-recorded single-image comparison is documented below; broader accuracy and performance benchmarks remain future work.
