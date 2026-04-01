import os
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt


path='C:\\Users\\Elastomeros Fernando\\Nextcloud\\Papers\\Software\\Compresión\\'

largest_column_count = 0

df_list = []
for files in os.listdir(path):
    if files.endswith('.csv'):
        df = pd.read_csv(path+files,skiprows=6, header=None, sep=';',dtype=np.float64,encoding='latin-1',on_bad_lines='skip')
        df_list.append(df)
reps     = len(df_list)
strain   = {}
stress   = {}

if True: #true if csv coming from our INSTRON
    for i in range(reps):
        #y axis
        stress["stress{0}".format(i)] = df_list[i].values[:,3]
        print('Added stress ',i+1)
        #x axis
        strain["strain{0}".format(i)] = df_list[i].values[:,4]
        print('Added strain ',i+1)

fig1 = plt.figure()
for i in range(reps):
    plt.plot(strain["strain{0}".format(i)],stress["stress{0}".format(i)],label='Sample {0}'.format(i+1))
plt.legend()
plt.xlabel(r'$\epsilon$'+' (%)')
plt.ylabel(r'$\sigma$'+' (MPa)')
plt.title('Full compression set curves')
plt.show()


pleased   = False
sec_value = True
if sec_value:
    while not pleased:
        #precycling = input('Did you see precycling on the curves? Hit Enter if not. ')
        precycling = True
        if precycling: #true if precycling
            points = int(input('How many points do you want to remove? '))
            fig2 = plt.figure()
            for i in range(reps):
                    #y axis
                    stress["stress{0}".format(i)] = df_list[i].values[points:len(df_list[i]),3]
                    print('Precycling removed from stress ',i+1)
                    #x axis
                    strain["strain{0}".format(i)] = df_list[i].values[points:len(df_list[i]),4]
                    print('Precycling removed from strain ',i+1)
                    plt.scatter(strain["strain{0}".format(i)],stress["stress{0}".format(i)],label='Sample {0}'.format(i+1))
            plt.legend()
            plt.xlabel(r'$\epsilon$'+' (%)')
            plt.ylabel(r'$\sigma$'+' (MPa)')
            plt.title('Compression set curves without precycling')
            plt.show()
            pleased = input('Was precycling removed correctly? Hit Enter if not. ')
        else:
            pleased = True


maxstresses      = []
maxstressesindex = []
for i in range(reps):
    strain["strain{0}".format(i)]=strain["strain{0}".format(i)] - strain["strain{0}".format(i)][0]+1#adjust the first point as close as possible to 1

    stress["stress{0}".format(i)]=stress["stress{0}".format(i)] - stress["stress{0}".format(i)][0]#adjust the first point as close as possible to 0
    maxstresses += [max(stress['stress{0}'.format(i)])]
    maxstressesindex += [np.argmax(stress['stress{0}'.format(i)])]
    length = len(strain["strain{0}".format(i)])
print(maxstresses)
print(maxstressesindex)

A1=0
A2=0
for i in range(reps):
    for j in range(length):
        if j <= maxstressesindex[i]:
            A1 += (strain["strain{0}".format(i)][j+1]-strain["strain{0}".format(i)][j])*(stress["stress{0}".format(i)][j+1]-stress["stress{0}".format(i)][j])
        else:
            A2 += (strain["strain{0}".format(i)][j+1]-strain["strain{0}".format(i)][j])*(stress["stress{0}".format(i)][j+1]-stress["stress{0}".format(i)][j])
if False: #true to create a csv file with the experimental curve corrected
    pd.DataFrame(np.array([strain["strain0"],stress["stress0"]]).T).to_csv(path+"curva_exp"+files+".csv",header=None)
    print('File created')

print('A1')
print(A1)
print('A2')
print(A2)
print('')
print(A1-A2)

fig3 = plt.figure()
for i in range(reps):
    plt.plot(strain["strain{0}".format(i)],stress["stress{0}".format(i)],label='Sample {0}'.format(i+1))
plt.legend()
plt.xlim(left=0)
plt.ylim(bottom=0)
plt.xlabel(r'$\epsilon$'+' (%)')
plt.ylabel(r'$\sigma$'+' (MPa)')
plt.title('Compression set curves corrected')
plt.show()

strain1   = {}
stress1   = {}
strain2   = {}
stress2   = {}

for i in range(reps):
    strain1["strain{0}".format(i)]=strain["strain{0}".format(i)][0:maxstressesindex[i]]
    stress1["stress{0}".format(i)]=stress["stress{0}".format(i)][0:maxstressesindex[i]]

    strain2["strain{0}".format(i)]=strain["strain{0}".format(i)][maxstressesindex[i]:length-1]
    stress2["stress{0}".format(i)]=stress["stress{0}".format(i)][maxstressesindex[i]:length-1]

if True:
    fig3 = plt.figure()
    for i in range(reps):
        plt.plot(strain1["strain{0}".format(i)],stress1["stress{0}".format(i)],'bo',label='Sample {0}'.format(i+1))
        plt.plot(strain2["strain{0}".format(i)],stress2["stress{0}".format(i)],'ro',label='Sample {0}'.format(i+1))
        plt.fill_between(strain1["strain{0}".format(i)],stress1["stress{0}".format(i)],stress2["stress{0}".format(i)],color='red',alpha=0.2)

plt.legend()
plt.xlim(left=0)
plt.ylim(bottom=0)
plt.xlabel(r'$\epsilon$'+' (%)')
plt.ylabel(r'$\sigma$'+' (MPa)')
plt.title('Compression set curves corrected')
plt.show()