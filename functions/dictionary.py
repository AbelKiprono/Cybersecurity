# dictionary =  A changeable, unordered collection of unique key: valiue pairs
#               Fast because they use hashing, allow us to access a value quickly

capitals =  {'USA':'Washington DC',
             'India': 'New Delhi',
             'China':'Beijing',
              'Russia':'Moscow'
            }
capitals.update({'Germany':'Berlin'})
capitals.update({'USA': 'Los Vegas'})
capitals.pop('China')
capitals.clear()
#print(capitals['Russia'])
print(capitals.get('Germany'))
print(capitals.keys())
print(capitals.values())
print(capitals.items())

for key,value in capitals.items():
    print(key,value)