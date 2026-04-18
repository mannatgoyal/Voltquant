from kedro.pipeline import Pipeline, node
from .nodes import merge_datasets, clean_data, apply_gan

def create_pipeline(**kwargs):
    return Pipeline([
        node(merge_datasets, ["data1", "data2"], "merged_data"),
        node(clean_data, "merged_data", "clean_data"),
        node(apply_gan, "clean_data", "augmented_data"),
    ])