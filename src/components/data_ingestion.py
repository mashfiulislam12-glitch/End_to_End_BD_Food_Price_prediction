import os
import sys
import pandas as pd
from src.exception import CustomException
from src.configuration.database_connection import read_database
from src.logger import logging
from src.entity.artifact_entity import Data_Ingsetion_Artifact
from src.entity.config_entity import Data_Ingestion_Config

class DataIngestion:
    def __init__(self,
                data_ingestion_config:Data_Ingestion_Config):
        self.data_ingestion_config=data_ingestion_config

    def data_ingestion(self):
        try:
            logging.info('import data from database')
            sql_query='SELECT * FROM bd_food_price'
            df=read_database(sql_query)
            logging.info('data read successfully')
            df['date']=pd.to_datetime(df['date'])

            df['day_of_week']=df['date'].dt.day_name()
            df['day']=df['date'].dt.day
            df['month']=df['date'].dt.month_name()
            df=df.sort_values(by='date')
            
            df=df.drop(columns=['id','market_id','latitude','longitude','commodity_id','currency','usdprice','date']) 

            df=df[df['price']<1000]

            for i in df.index:
                if df.loc[i,'unit']=='12 KG':
                    df.loc[i,'price']=df.loc[i,'price']/12
                    df.loc[i,'unit']='KG'
                elif df.loc[i,'unit']=='100 KG':
                    df.loc[i,'price']=df.loc[i,'price']/100
                    df.loc[i,'unit']='KG'
                elif df.loc[i,'unit']=='500 G':
                    df.loc[i,'price']=df.loc[i,'price']*2
                    df.loc[i,'unit']='KG'
                elif df.loc[i,'unit']=='10 pcs':
                    df.loc[i,'price']=df.loc[i,'price']/10
                    df.loc[i,'unit']='1 piece'


                n=int(len(df)*0.8)
                df_train=df.iloc[:n]
                df_test=df.iloc[n:]

                raw_data_file_path=self.data_ingestion_config.raw_data_file_path
                os.makedirs(os.path.dirname(raw_data_file_path),exist_ok=True)
                df.to_csv(raw_data_file_path,index=False,header=True)
                logging.info('raw data saved')

                train_data_file_path=self.data_ingestion_config.train_data_file_path
                os.makedirs(os.path.dirname(train_data_file_path),exist_ok=True)
                df_train.to_csv(train_data_file_path)
                logging.info('train data saved')

                test_data_file_path=self.data_ingestion_config.test_data_file_path
                os.makedirs(os.path.dirname(test_data_file_path),exist_ok=True)
                df_test.to_csv(test_data_file_path)
                logging.info('test data saved')

                data_ingestion_artifact=Data_Ingsetion_Artifact(
                    data_file_path=raw_data_file_path,
                    train_data_file_path=train_data_file_path,
                    test_data_file_path=test_data_file_path
                )
                logging.info('data successfully ingested')
                return data_ingestion_artifact
        except Exception as e:
            raise CustomException(e,sys)


    def initiate_data_ingestion(self):
        try:
            logging.info('data ingestion inintiated')
            data_ingestion_artiact=self.data_ingestion()
            return data_ingestion_artiact
        except Exception as e:
            raise CustomException(e,sys)

if __name__=='__main__':

    data_ingestion=DataIngestion(
        data_ingestion_config=Data_Ingestion_Config()
    )
    data_ingestion.initiate_data_ingestion()
    