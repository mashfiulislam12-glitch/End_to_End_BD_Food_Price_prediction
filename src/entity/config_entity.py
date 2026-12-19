from dataclasses import dataclass
import os

ARTIFACT_DIR='artifacts'

@dataclass
class Data_Ingestion_Config():
    data_ingestion_dir:str=os.path.join(ARTIFACT_DIR,'data_ingestion')
    raw_data_file_path:str=os.path.join(data_ingestion_dir,'data.csv')
    train_data_file_path:str=os.path.join(data_ingestion_dir,'train.csv')
    test_data_file_path:str=os.path.join(data_ingestion_dir,'test.csv')