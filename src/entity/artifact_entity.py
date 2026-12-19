from dataclasses import dataclass

@dataclass
class Data_Ingsetion_Artifact():
    data_file_path:str
    train_data_file_path:str
    test_data_file_path:str

