Project Scenario:
You are cleaning a raw export of customer support tickets before feeding them into an analytics dashboard. 
Customer names have inconsistent whitespace and casing,contact emails are buried inside messy notes, and 
ticket priorities need standardized tags extracted from bracketed prefixes like [HIGH] or [LOW].
import pandas as pd

# Project Scenario:
# Clean messy customer support ticket strings, standardize names, and extract
# priority tags and email addresses using Pandas vectorized .str methods.

tickets_data = {
    'Ticket_ID': ['TK-101', 'TK-102', 'TK-103', 'TK-104', 'TK-105'],
    'Raw_Name': ['  ananya sharma ', 'ROHAN VERMA', '  priya_nair', 'Vikram   Rao ', '  neha gupta  '],
    'Subject': [
        '[HIGH] Payment failed on checkout',
        '[low] Question about return policy',
        '[MEDIUM] Order delayed in transit',
        '[HIGH] Account locked after reset',
        '[LOW] Update shipping address'
    ],
    'Notes': [
        'Reach customer at ananya.s@example.com ASAP',
        'Callback requested; email: rohan99@mail.org',
        'Contact via priya_nair@shop.in for updates',
        'Escalated to tech; user vikram.rao@corp.co',
        'No urgent follow-up needed: neha.g@domain.com'
    ]
}

# Tasks:
# 1. Create a DataFrame named `df` from `tickets_data`.
df = pd.DataFrame(tickets_data)

# 2. Clean `'Raw_Name'` into a new `'Clean_Name'` column by stripping outer spaces,
#    replacing underscores with spaces, collapsing multiple spaces into one, and converting to Title Case.
df['Clean_Name'] = (
    df['Raw_Name']
    .str.strip()
    .str.replace('_', ' ', regex=False)
    .str.replace(r'\s+', ' ', regex=True)
    .str.title()
)
  
# 3. Extract the priority label inside brackets from `'Subject'` (e.g., 'HIGH', 'LOW', 'MEDIUM')
#    into an uppercase `'Priority'` column using `.str.extract()`.
df['Priority'] = df['Subject'].str.extract(r'\[(.*?)\]')[0].str.upper()
  
# 4. Extract the email address from `'Notes'` into an `'Email'` column using `.str.extract()`,
#    then print `df[['Ticket_ID', 'Clean_Name', 'Priority', 'Email']]`.
df['Email'] = df['Notes'].str.extract(r'([\w\.-]+@[\w\.-]+\.\w+)')[0]

print(df[['Ticket_ID', 'Clean_Name', 'Priority', 'Email']])

  Ticket_ID     Clean_Name Priority                 Email
0    TK-101  Ananya Sharma     HIGH  ananya.s@example.com
1    TK-102    Rohan Verma      LOW      rohan99@mail.org
2    TK-103     Priya Nair   MEDIUM    priya_nair@shop.in
3    TK-104     Vikram Rao     HIGH    vikram.rao@corp.co
4    TK-105     Neha Gupta      LOW     neha.g@domain.com
