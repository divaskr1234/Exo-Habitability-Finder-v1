import numpy as np                                  # for math stuff and arrays
import requests as req                              # for API handling
import pandas as pd                                 # for data managing and dataframes
import io                                           # for input/output handling
import tkinter as tk                                # for GUI handling
                                                   

def find_exoplanets():                                                                                      # define a function to find exoplanets

    data = 'https://exoplanetarchive.ipac.caltech.edu/'                                                     # this is the API call to get the data from the NASA Exoplanet Archive                                                       
    query = 'select pl_name,pl_orbper,pl_rade,pl_bmasse,st_teff,st_rad,st_mass,st_lum,st_age from pscomppars' # query to get the data columns we are getting data from 
    query_params = {'query': query, 'format': 'csv'}                                                        # define the query parameters for the API request

    print('Connecting to NASA Exoplanet Archive...')                                                        # print a message to indicate that the connection is being established)

    try:
        data = req.get('https://exoplanetarchive.ipac.caltech.edu/TAP/sync', params=query_params)

        if data.status_code == 200:                                                                         # check if the request was successful (status code 200)
            data_stream = io.StringIO(data.text)                                                            # create a string stream from the data text
            dataframe = pd.read_csv(data_stream)                                                            # read the data into a pandas dataframe
            pd.set_option('display.max_columns', None)                                                      # set pandas option to display all columns
            pd.set_option('display.max_rows', None)                                                         # set pandas option to display all rows
            pd.set_option('display.width', 1000)                                                            # set pandas option to display the full width of the dataframe
            print(dataframe.head(100))                                                                      # the amount of rows of data shown in the table format
            print(f"Table created, Dimensions: {dataframe.shape}")
            return dataframe
        else:
            print('Error: Could not connect to NASA Exoplanet Archive. Status code:', data.status_code)     # print an error message if the request was not successful
        
    except req.RequestException as e:
        print(f"Error fetching data: {e}")
    
    finally:
        data.close()                                                                                        # close the connection to the API

# to call this function, just type find_exoplanets()

# now creating a filter system for the dataframe to find exoplanets given certain constraints.


# TODO: clean up the filter code by making a for loop with an array that stores all the different filter titles and the corresponding column names, then use a for loop to create the filter entry boxes and labels, this will make the code more compact and easier to read

def filter_exoplanets(dataframe):
    root = tk.Tk()                                                                                          # create a new tkinter window
    root.title("Exoplanet Filter")
    root.geometry("400x600")                                                                                # set the size of the window

    tk.Label(root, text="Orbital Period (Days): ").pack()
    minop = tk.Frame(root)
    minop.pack()
    tk.Label(minop, text="Min: ").pack(side="left")
    min_orbper = tk.Entry(minop); min_orbper.pack(side="left", padx=5)
    maxop = tk.Frame(root)
    maxop.pack()
    tk.Label(maxop, text="Max: ").pack(side="left")
    max_orbper = tk.Entry(maxop); max_orbper.pack(side="left", padx=5)
    

    tk.Label(root, text="Planet Radius (Earth Radii): ").pack()
    minrad = tk.Frame(root)
    minrad.pack()
    tk.Label(minrad, text="Min: ").pack(side="left")
    min_rade = tk.Entry(minrad); min_rade.pack(side="left", padx=5)
    maxrad = tk.Frame(root)
    maxrad.pack()
    tk.Label(maxrad, text="Max: ").pack(side="left")
    max_rade = tk.Entry(maxrad); max_rade.pack(side="left", padx=5)


    tk.Label(root, text="Planet Mass (Earth Masses): ").pack()
    minmass = tk.Frame(root)
    minmass.pack()
    tk.Label(minmass, text="Min: ").pack(side="left")
    min_bmasse = tk.Entry(minmass); min_bmasse.pack(side="left", padx=5)
    maxmass = tk.Frame(root)
    maxmass.pack()
    tk.Label(maxmass, text="Max: ").pack(side="left")
    max_bmasse = tk.Entry(maxmass); max_bmasse.pack(side="left", padx=5)


    tk.Label(root, text="Stellar Temperature (Kelvin): ").pack()
    minStemp = tk.Frame(root)
    minStemp.pack()
    tk.Label(minStemp, text="Min: ").pack(side="left")
    min_teff = tk.Entry(minStemp); min_teff.pack(side="left", padx=5)
    maxStemp = tk.Frame(root)
    maxStemp.pack()
    tk.Label(maxStemp, text="Max: ").pack(side="left")
    max_teff = tk.Entry(maxStemp); max_teff.pack(side="left", padx=5)


    tk.Label(root, text="Stellar Radius (Solar Radii): ").pack()
    minSrad = tk.Frame(root)
    minSrad.pack()
    tk.Label(minSrad, text="Min: ").pack(side="left")
    min_rad = tk.Entry(minSrad); min_rad.pack(side="left", padx=5)
    maxSrad = tk.Frame(root)
    maxSrad.pack()
    tk.Label(maxSrad, text="Max: ").pack(side="left")
    max_rad = tk.Entry(maxSrad); max_rad.pack(side="left", padx=5)
    

    tk.Label(root, text="Stellar Mass (Solar Masses): ").pack()
    minSmass = tk.Frame(root)
    minSmass.pack()
    tk.Label(minSmass, text="Min: ").pack(side="left")
    min_smass = tk.Entry(minSmass); min_smass.pack(side="left", padx=5)
    maxSmass = tk.Frame(root)
    maxSmass.pack()
    tk.Label(maxSmass, text="Max: ").pack(side="left")
    max_smass = tk.Entry(maxSmass); max_smass.pack(side="left", padx=5)


    tk.Label(root, text="Stellar Luminosity (Solar Luminosities): ").pack()
    minSlum = tk.Frame(root)
    minSlum.pack()
    tk.Label(minSlum, text="Min: ").pack(side="left")
    min_lum = tk.Entry(minSlum); min_lum.pack(side="left", padx=5)
    maxSlum = tk.Frame(root)
    maxSlum.pack()
    tk.Label(maxSlum, text="Max: ").pack(side="left")
    max_lum = tk.Entry(maxSlum); max_lum.pack(side="left", padx=5)


    tk.Label(root, text="Stellar Age (Gyr): ").pack()
    minSage = tk.Frame(root)
    minSage.pack()
    tk.Label(minSage, text="Min: ").pack(side="left")
    min_age = tk.Entry(minSage); min_age.pack(side="left", padx=5)
    maxSage = tk.Frame(root)
    maxSage.pack()
    tk.Label(maxSage, text="Max: ").pack(side="left")
    max_age = tk.Entry(maxSage); max_age.pack(side="left", padx=5)

    results = {}

    # since we have defined the filter window itself and shown the options there, we still need to actually apply the filter to the data, so create another function:
    def apply_filter():
        filtered = dataframe.copy()                                                                         # create a copy of the dataframe to filter
        min_orbper_val = min_orbper.get()                                                                   # this stores the values that are entered in the entry boxes and stores them as variables to be used in the filter system
        max_orbper_val = max_orbper.get()
        min_rade_val = min_rade.get()
        max_rade_val = max_rade.get()
        min_bmasse_val = min_bmasse.get()
        max_bmasse_val = max_bmasse.get()
        min_teff_val = min_teff.get()
        max_teff_val = max_teff.get()
        min_rad_val = min_rad.get()
        max_rad_val = max_rad.get()
        min_smass_val = min_smass.get()
        max_smass_val = max_smass.get()
        min_lum_val = min_lum.get()
        max_lum_val = max_lum.get()
        min_age_val = min_age.get()
        max_age_val = max_age.get()


    # this will check if the value that is entered in the entry point is not equal to 0 or not, if it isnt 0, it proceeds to filter out the dataframe based on the minimum and maximum values that are entered into the entry field

        if min_orbper_val != '':                               
            filtered = filtered[filtered['pl_orbper'] >= float(min_orbper_val)]
        if max_orbper_val != '':
            filtered = filtered[filtered['pl_orbper'] <= float(max_orbper_val)]
        if min_rade_val != '':
            filtered = filtered[filtered['pl_rade'] >= float(min_rade_val)]
        if max_rade_val != '':
            filtered = filtered[filtered['pl_rade'] <= float(max_rade_val)]
        if min_bmasse_val != '':
            filtered = filtered[filtered['pl_bmasse'] >= float(min_bmasse_val)]
        if max_bmasse_val != '':
            filtered = filtered[filtered['pl_bmasse'] <= float(max_bmasse_val)]
        if min_teff_val != '':
            filtered = filtered[filtered['st_teff'] >= float(min_teff_val)]
        if max_teff_val != '':
            filtered = filtered[filtered['st_teff'] <= float(max_teff_val)]
        if min_rad_val != '':
            filtered = filtered[filtered['st_rad'] >= float(min_rad_val)]
        if max_rad_val != '':
            filtered = filtered[filtered['st_rad'] <= float(max_rad_val)]
        if min_smass_val != '':
            filtered = filtered[filtered['st_mass'] >= float(min_smass_val)]
        if max_smass_val != '':
            filtered = filtered[filtered['st_mass'] <= float(max_smass_val)]
        if min_lum_val != '':
            filtered = filtered[filtered['st_lum'] >= float(min_lum_val)]
        if max_lum_val != '':
            filtered = filtered[filtered['st_lum'] <= float(max_lum_val)]
        if min_age_val != '':
            filtered = filtered[filtered['st_age'] >= float(min_age_val)]
        if max_age_val != '':
            filtered = filtered[filtered['st_age'] <= float(max_age_val)]

        print(filtered)
        print(f"Found {len(filtered)} exoplanets matching the criteria.")
        return filtered  # return the filtered dataframe

    tk.Button(root, text="Apply Filter", command=apply_filter).pack()                                       # creates a button to apply the filters, this includes the command of apply_filter

    # NOTE: apply_filter does not have a () at the end because if it did it would run immediately without the need of actually applying/clicking the button

    root.mainloop()                                                                                         # start the tkinter main loop to display the window
    

filter_exoplanets(find_exoplanets())                                                                        # call the filter function with the dataframe returned from find_exoplanets
