from operator import itemgetter

def leggi_parametri(nome_file):

    lista_parametri = []
    with open(nome_file, 'r', encoding='utf-8') as f:

        for line in f:
            campi = line.rstrip().split(',')
            data = campi[0].split('/')
            data = data[2] + data[1] + data[0]
            parametro = {'data': data,
                         'data_stampa': campi[0],
                         'parametro': campi[1]}
            lista_parametri.append(parametro)

    #print(lista_parametri)
    return lista_parametri



def leggi_manutenzione(nome_file):

    lista_manutenzioni = []
    with open(nome_file, 'r', encoding='utf-8') as f:

        for line in f:
            campi = line.rstrip().split(',')
            data = campi[1].split('/')
            data = data[2] + '0' + data[1] + data[0]
            manutenzione = {'operazione': campi[0],
                            'data': data,
                            'data_stampa': campi[1],
                            'prezzo': int(campi[2])}
            lista_manutenzioni.append(manutenzione)

    #print(lista_manutenzioni)
    return lista_manutenzioni

def trova_prezzi(l_parametri, l_manutenzioni):

    manutenzioni_stampa = []
    for par in l_parametri:
        if par['parametro'] == 'a':
            print(f"Le operazioni effettuate prima del {par['data_stampa']} sono:")
            for man in l_manutenzioni:
                if man['data'] <= par['data']:
                    manutenzioni = {'operazione': man['operazione'],
                                    'data': man['data'],
                                    'data_stampa': man['data_stampa'],
                                    'prezzo': man['prezzo']}
                    manutenzioni_stampa.append(manutenzioni)
        if par['parametro'] == 'p':
            print(f"Le operazioni effettuate dopo del {par['data_stampa']} sono:")
            for man in l_manutenzioni:
                if man['data'] >= par['data']:
                    manutenzioni = {'operazione': man['operazione'],
                                    'data': man['data'],
                                    'data_stampa': man['data_stampa'],
                                    'prezzo': man['prezzo']}
                    manutenzioni_stampa.append(manutenzioni)

    return manutenzioni_stampa

def stampa(m_stampa):
    for diz in sorted(m_stampa, key=itemgetter('data')):
        print(f"{diz['operazione']} in data {diz['data_stampa']} costo {diz['prezzo']} euro")

    max_costosa = (max(m_stampa, key=itemgetter('prezzo')))
    print(f"\nLa manutenzione più costosa è stata {max_costosa['operazione']} del {max_costosa['data_stampa']} costo {max_costosa['prezzo']}")

def main():
    lista_parametri = leggi_parametri('parametri.txt')
    lista_manutenzioni = leggi_manutenzione('manutenzione.txt')
    manutenzione_stampa = trova_prezzi(lista_parametri, lista_manutenzioni)
    stampa(manutenzione_stampa)
main()
