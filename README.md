# ISM2411 Capstone - IT Help Desk Ticket Analysis
## Author

Christopher Estevez  
ISM2411 - Python for Business

Capstone Video Link: https://youtu.be/BDdCA6MOISw

## Project Overview

This project analyzes approximately 5,000 IT help desk tickets from an IT services company. The analysis cleans the raw dataset, examines billed revenue, resolution time, client size, and support-channel usage, and presents the results through four labeled charts.

## Business Questions

1. Which ticket category contributed the most total billed revenue?
2. Which ticket category required the longest average resolution time?
3. Which client-size segment contributed the most total billed revenue?
4. Which support channel handled the highest ticket volume?

## Project Files

- `capstone_it_helpdesk.py` - Loads, cleans, analyzes, and visualizes the data.
- `data/capstone_it_helpdesk.csv` - Original raw dataset.
- `data/capstone_it_helpdesk_cleaned.csv` - Cleaned dataset created by the script.
- `charts/question1.png` - Billed revenue by ticket category.
- `charts/question2.png` - Average resolution time by ticket category.
- `charts/question3.png` - Billed revenue by client size.
- `charts/question4.png` - Ticket volume by support channel.
- `report.pdf` - Written report containing the questions, charts, findings, and recommendation.
- `report.txt` - Written report containing the questions, charts, findings, and recommendation.

## How to Run the Project

1. Download or clone this repository.
2. Open the repository folder in VS Code.
3. Install the required packages:

`pip install pandas matplotlib`

4. Run the analysis:

`python capstone_it_helpdesk.py`

5. The cleaned dataset will be saved in the `data` folder, and the four charts will be saved in the `charts` folder.

## AI Disclosure

Microsoft Copilot was used in Generator mode for pandas and matplotlib syntax assistance and in Explainer mode to help understand and correct errors encountered during data cleaning.