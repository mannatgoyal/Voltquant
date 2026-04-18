from kedro.pipeline import Pipeline
from voltquant.pipelines.preprocessing.pipeline import create_pipeline

def register_pipelines() -> dict[str, Pipeline]:
    return {
        "__default__": create_pipeline(),
        "preprocessing": create_pipeline(),
    }