import glob # to use the golb function (a pattern- in the extraction phase)
import pandas as pd 
import xml.etree.ElementTree as ET # to parse the data from the XML file.
from datetime import datetime  

log_file = "log_file.txt" # stores all the logs
target_file = "transformed_data.csv" # to store the final output data

def extract_from_csv(file_to_process): 
    dataframe = pd.read_csv(file_to_process) 
    return dataframe 
# A function to extract the data from (csv) file formats 

def extract_from_json(file_to_process): 
    dataframe = pd.read_json(file_to_process, lines=True) 
    return dataframe 
# A function to extract the data from (json) file formats

def extract_from_xml(file_to_process): 
    data_list = [] # an empty list to store the data and then append to the dataframe object
    tree = ET.parse(file_to_process) # Loads the XML file and builds a tree structure.
    root = tree.getroot() # Locates the "parent" tag of the file to begin navigation.
    for person in root: # finds the tags by iterating over every row of the XML file
        car_model = person.find("car_model").text
        year_of_manufacture = person.find("year_of_manufacture").text
        price = float(person.find("price").text) 
        fuel = person.find("fuel").text
        data_list.append({"car_model": car_model, "year_of_manufacture": year_of_manufacture,
                          "price": price, "fuel": fuel}) # the column headers must be known to add the data to them
        dataframe = pd.DataFrame(data_list) 
    return  dataframe

def extract(): 
    extracted_data = pd.DataFrame(columns=['car_model','year_of_manufacture','price', 'fuel'])

    for csvfile in glob.glob("*.csv"):   # pattern matching function that iterate over each file ending with (.csv), 
                                         # Processing all the csv files. Except the target file created earlier.
        if csvfile != target_file:  # checking if the file is not the target file.
            extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_csv(csvfile))], ignore_index=True) 
          
    for jsonfile in glob.glob("*.json"):     # processing all the json files.
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_json(jsonfile))], ignore_index=True) 
     
    for xmlfile in glob.glob("*.xml"):       # processing all the xml files.
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_xml(xmlfile))], ignore_index=True)

    return extracted_data 

def transform(data): 
    ''' rounds off to two decimals
    '''
    data['price'] = round(data.price ,2) 
    
    return data 

def load_data(target_file, transformed_data): 
    ''' This function takes the dataframe transfomed data and saves it as a csv in the target_file created earlier
    '''
    transformed_data.to_csv(target_file)

def log_progress(message): 
    ''' to record the progress of the different operations.
    '''
    timestamp_format = '%Y-%h-%d-%H:%M:%S' # Year-Monthname-Day-Hour-Minute-Second 
    now = datetime.now() # current timestamp
    timestamp = now.strftime(timestamp_format) # formats the datetime as a string.
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n')

log_progress("ETL Process Started") # the initialization of the ETL process 
 
log_progress("Extract phase Started") # the beginning of the Extraction process
extracted_data = extract() 
 
log_progress("Extract phase Ended") # the completion of the Extraction process

log_progress("Transform phase Started") # the beginning of the Transformation process 
transformed_data = transform(extracted_data) 
print("Transformed Data") 
print(transformed_data) 
 
log_progress("Transform phase Ended") # the completion of the Transformation process 
  
log_progress("Load phase Started") # the beginning of the Loading process
load_data(target_file,transformed_data) 
  
log_progress("Load phase Ended") # the completion of the Loading process
 
log_progress("ETL Job Ended") # the completion of the ETL process  