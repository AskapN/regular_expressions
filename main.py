import csv
import re


with open("BD/phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

def get_standard_fio(import_list):
    header = import_list.pop(0)
    fio = [" ".join(row[:2]).split() for row in import_list]
    form_fio = []
    idx = 0
    for elem in import_list:
        elem[:len(fio[idx])] = fio[idx]
        idx += 1
        form_fio.append(elem)
    form_fio.insert(0, header)
    return form_fio

def get_standard_phone_number(table_with_form_fio):
    phone_pattern = re.compile(
        r'(\+7|8)?\s*\(?(\d{3})\)?\s*\D?(\d{3})[-\s+]?(\d{2})-?(\d{2})((\s)?\(?(доб.)?\s?(\d+)\)?)?')
    phone_substitution = r'+7(\2)\3-\4-\5\7\8\9'
    for column in table_with_form_fio:
        column[5] = phone_pattern.sub(phone_substitution, column[5])
    return table_with_form_fio

def merge_duplicates(check_format_table):
    new_table = []
    for line in check_format_table:
        first_name = line[0]
        last_name = line[1]
        for el in check_format_table:
            first_name_for_compare = el[0]
            last_name_for_compare = el[1]
            if first_name == first_name_for_compare and last_name == last_name_for_compare:
                if line[2] == '':
                    line[2] = el[2]
                if line[3] == '':
                    line[3] = el[3]
                if line[4] == '':
                    line[4] = el[4]
                if line[5] == '':
                    line[5] = el[5]
                if line[6] == '':
                    line[6] = el[6]
        if line not in new_table:
            new_table.append(line)
    return new_table


if __name__ == "__main__":
    standard_fio = get_standard_fio(contacts_list)
    standard_phone_number = get_standard_phone_number(standard_fio)
    final_table = merge_duplicates(standard_phone_number)

    with open("BD/phonebook.csv", "w", newline='', encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(final_table)