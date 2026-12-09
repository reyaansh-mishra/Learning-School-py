'''Define a function named create country_alpha3_dictionary(country_tuples_list) which takes a list of tuples as a parameter.
Each tuple consists of a country name and a 3-character country code.

The function creates and returns a dictionary where each key-value pair consists of a country name (key) and the corresponding 3-character country code (value) in the parameter list of tuples. For example, the following code fragment:
values[('Australia', 'AUS'), ('New Zealand', 'NZL)] a dict create_country_alpha3_dictionary (values) print(a_dict)
produces:
['Australia': 'AUS', 'New Zealand': 'NZL')
Note: you can assume that the parameter is not empty.'''

def create_country_alpha3_dictionary(lis):
        l: dict[str, int] = {}
        for i in lis:
                l[i[0]] = i[1]
                print(l)
        return l

print(create_country_alpha3_dictionary([('Australia', 'AUS'), ('New Zealand', 'NZL')]))