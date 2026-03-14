

import subprocess
import argparse

try: 
	import glob, shutil, sys, os, pathlib
except:
	print ("glob, shutil, sys, os  library is not installed")
	exit()

CurrentDirectory = os.getcwd()
print(CurrentDirectory)
#GerbV_location = CurrentDirectory + '/' + "GerbV"

file_path = os.path.abspath(__file__)
# print("file_path")
# print(file_path)

path = pathlib.Path(file_path)
path_to_GerbV = str(path.parent) + '/GerbV/gerbv.exe'



Debug = 1

	
def Gerbv_IO(input_file, CurrentDirectory, path_to_GerbV, type):

	head, tail = os.path.split(input_file)

	#Exported file goes in the GerbV directory 
	output_file = CurrentDirectory + '//GerbV//' + tail
	log(output_file)

	input_file_full_path = CurrentDirectory + '/' + input_file
	log(input_file_full_path)

	if type=="GBR":
		output_type = "rs274x"

	if type=="drill":
		output_type = "drill"   # verify this

	# Construct the command list
	command = [path_to_GerbV, "-x", output_type, "-o", output_file, input_file_full_path]  

	# Run the command
	subprocess.run(command)




#add the kicad, eagle extension to allowed _GBR, scrape up weird ones
allowed_gbr = ["grb", "gbr", "gbl", "gbs", "gbp", "gbo", "gm1", "gm2", "gm3", "gm4", "gm5", "gm6", "gm7", "gm8", "gm9", "gm10", "gm11","gm12",
"gm13", "gm14", "gm15", "gm16", "gm17", "gm18","gm19", "gm20", "gtl", "gts", "gtp", "gto", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8",
"g9", "g10", "g11", "g12", "g13", "g14", "g15", "g16", "g17", "g18", "g19", "g20", "art", "ly2", "ly3", "ly4", "ly5", "ly6", "ly7", "ly8",
"ly9", "ly10", "ly11", "ly12", "ly13", "ly14", "ly15", "ly16", "ly17", "ly18", "ly19", "ly20", "bor", "art", "pho"  ]


allowed_DRL = ["drl","xln", "txt"]

ignore_list = ["xyrs", "pdf", "csv", "xlsx"]




def log(s):
    if Debug == 1:
        print(s)







print("----------GerbV IO---------")



filesInDirectory =  os.listdir()
log("Files in directory")
log(filesInDirectory)
print("----")
log

gerber_list_clean=[]
drill_list_clean=[]
remove_from_list=[]

#Separate Known file extensions into gerbers and drills
for i in filesInDirectory:
	log(i)
	for allowed_extension in allowed_gbr:
		if i.lower().endswith(allowed_extension):
			log(allowed_extension)
			gerber_list_clean.append(i)

	for allowed_extension in allowed_DRL:
		if i.lower().endswith(allowed_extension):
			log(allowed_extension)
			drill_list_clean.append(i)


#Remove Duplicates by converting to a set and back to a list
gerber_list_clean = list(set(gerber_list_clean))
#print(gerber_list_clean) 



# Remove used items from the filesInDirectory list to find Orphans
for i in gerber_list_clean:
	if i in gerber_list_clean:
		filesInDirectory.remove(i)

for i in drill_list_clean:
	if i in drill_list_clean:
		filesInDirectory.remove(i)



log("Gerber_list_clean")
log(gerber_list_clean)
log("--")

log("drill_list_clean")
log(drill_list_clean)
log("--")

print("The following files were not processed.")
print(filesInDirectory)
print("--")




#create GerbV Folder
newpath = CurrentDirectory + "\\GerbV\\"
if not os.path.exists(newpath):
    os.makedirs(newpath)


log("----- Import and Export files in GerbV----")
#Import/Export All files through GerbV
for i in gerber_list_clean:
	Gerbv_IO(i, CurrentDirectory, path_to_GerbV, "GBR")


for i in drill_list_clean:
	Gerbv_IO(i, CurrentDirectory, path_to_GerbV, "drill")

print("")
print("")
print("GerbV_IO Complete")