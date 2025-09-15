# tips for data analyst report

this repository contain a collection of tips and best practices for crating effective data analysis report. weather you`re a begginer or an experience analyst, these tips will help you communicate your findings clearly and effectively.

## step 1: installation by creating a python virtual environment
to set up a python virtual environment for this project, follow these steps:

```bash
# create a virtual environment
python -m venv env
# activate the virtual environment in windows using gitbash
source ./env/Scripts/activate  # on Windows

create a requirements.txt file and add libraries

# create a requirements.txt file and add the following libraries:
pandas
numpy
matplotlib
seaborn
# install required packages
pip install -r requirements.txt

or you can install packages one by one using pip:

```bash
pip install pandas numpy matplotlib seaborn
pip install ipykernel  openpyxl


## step 2: create a jupyter notebook

to create a jupyter notebook, follow these steps:

```bash
#create a ipynb file
mkdir scripts # create a directory named scripts
cd scripts # navigate into the scripts directory
touch 01_data_analysis.ipynb # create a jupyter notebook file
```

### 2.1: use of the github copilot for data analysis report
here is the prompt no. 1:

>1` i have df in this notebook, which is tips data. Act as a data analyst, and write the code using python libraries which is  pandas, numpy, seaborn, matplotlib and plotly, to do the basic data analytics task:
1. data composition report
2. data distribution report
3. data comparison report
4. data relationship report

>if you need to do the  statistics please install stats models and scipy libraries using code cells in jupyter notebook.

>if you want to create plot and whenever you do that, please interpret the results as i would like to submit that in a report form
lets see what you have got, i am really looking forward to your code without bugs and best possible plots.

```