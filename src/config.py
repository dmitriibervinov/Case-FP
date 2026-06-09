from pathlib import Path


CATEGORY_DATASET = (
    Path('../data/')
    / 'category.csv'
)

TRAIN_DATASET = (
    Path('../data/')
    / 'train.csv'
)

ROOT_DIR = (
    Path(__file__)
    .resolve()
    .parents[2]
)

print(ROOT_DIR)