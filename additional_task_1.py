types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def deduplicate(tickets):
    unique_tickets = []
    for tickets in tickets.values():
        # Создаю копию, иначе пропускаются значения при удалении
        tickets_copy = tickets.copy()
        for ticket in tickets_copy:
            if ticket in unique_tickets:
                tickets.remove(ticket)
            else:
                unique_tickets.append(ticket)

def get_tickets_by_type(types, tickets):
    tickets_by_type = {}
    for key, value in tickets.items():
        type_text = types[key]
        tickets_by_type[type_text] = value
    return tickets_by_type
    
deduplicate(tickets)
print(get_tickets_by_type(types, tickets))