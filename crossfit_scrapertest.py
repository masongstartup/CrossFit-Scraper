#this is a python script that goes through and counts
#the number of days that have included "bike", "run", or "row"
#by month from 2002 until 2025 and displays it

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
from tqdm import tqdm
from collections import defaultdict
import warnings

# SUPPRESS LIBRESSL WARNING
warnings.filterwarnings("ignore", category=UserWarning, module="urllib3")

#url = "https://www.crossfit.com/workout/2020/02"


#gets the data for the month
def scrape_month(year, month):
	url = f"https://www.crossfit.com/workout/{year}/{month:02d}"

	try:
		response = requests.get(url)
		if response.status_code != 200:
			print("error:(status{response.status_code})")
		
		soup = BeautifulSoup(response.text, "html.parser")

		#container = soup.find("div", class_="col-sm-6")
		container = soup.find("div", class_="container-hybrid")

		#checks if the div name is EXACTLY 'col-sm-6'
		def has_exact_class(tag):
			if tag.has_attr('class'):
				return tag['class'] == ['col-sm-6']
			return False

		daysArray = soup.find_all(has_exact_class)
		
		#if

		#print(daysArray)
		#soup.find_all("div", class_="col-sm-6")
		workouts = []

		#loop through all days of the month and add to workouts[]
		for div in daysArray:
			if div.find('p'):
				paragraphs = div.find_all('p')
				wod=""

				for p in paragraphs:
					wod += p.get_text()

				#print(wod + "/////")
				workouts.append(wod)
		#print(workouts)

		#count of each thing
		counts = {"bike": 0, "row": 0, "ski": 0}
		
		#get rid of any accidental duplicates
		uniqueworkouts = list(set(workouts))
		#print(len(uniqueworkouts))

		#print(len(workouts))

		#get count for each of the workouts
		for w in uniqueworkouts:
			text = w.lower()
			for key in counts:
					if key in text:
						counts[key] = counts[key] + 1
						break
			#if "row" in text:
				#print("[" + w + "]")	
				
			#counts[key] += text.count(key)
		#print(year, month)
		total = counts["bike"] + counts["row"] + counts["ski"]
		#print(str(month) + "/" + str(year) + "\t" + str(total))
		return counts
	except Exception as e:
		print("didn't work")
		print(e)

#loop through years 2002(beggining of CrossFit.com) to last year
for year in range(2002, 2025):
	#holds a dictionary of (bike, ski, row) for each month of this year
	thisYear = []

	#loop through months of the year
	for month in range(1, 13):
		thisYear.append(scrape_month(year, month))

	#variable to hold total for the year
	skitotal = 0
	biketotal = 0
	rowtotal = 0

	#add up total ski,bike and row for this year from each month dic
	for m in thisYear:
		skitotal += m["ski"]  
		biketotal += m["bike"]  
		rowtotal += m["row"] 
	
	#print out total for each year
	#print(year)
	print(str(year) + "\t" + " " + str(skitotal) + " " + str(biketotal) + " " + str(rowtotal), end='')
	#print("\tbike" + "\t" + str(biketotal))
	#print("\trow" + "\t" + str(rowtotal))
	print("\n")


