import csv
f_file = 'visit_log.csv'
s_file = 'funnel.csv'
with open('visit.log.csv', 'r', encoding='utf-8') as visit_file, \
        open('funnel.csv', 'w', newline='', encoding='utf-8') as funnel_file:
    line = visit_log.csv.reader(visit_file)
    funnel_writer = csv.writer(funnel_file)
    if len('row') >= 2:
        user_id = 'row'[0]
        source = 'row'[1]
        cotegory = 'row'[2]
    category= 'row'[3]
    funnel_writer.writerow([user_id, source, category])
    'writer'.writeheader()
    for row in visit_file:
        if row['category']:
            'writer'.writerow(row)