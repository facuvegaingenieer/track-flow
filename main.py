from extract.extract import extraccion_Api
from transform.transform import transform_to_DTO
from load.load import LoaderS3


class ETL_aws:
    df = extraccion_Api.extract()
    transformer_instance = transform_to_DTO()
    output_path = transformer_instance(df)
    LoaderS3.load(output_path, "parquets/track_dtos.parquet")


if __name__ == "__main__":
    ETL_aws()
