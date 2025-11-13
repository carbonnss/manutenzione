from operator import itemgetter

def leggi_parametri(nome_file):

    with open(nome_file, 'r', encoding='utf-8') as f:
        campi = f.readline().rstrip().split(',')
        dt = campi[0].split('/')
        data = dt[2] + dt[1] + dt[0]

        diz_parametri = {'data': data,
                         'data_stampa': campi[0],
                         'parametro': campi[1]}

    return diz_parametri

def leggi_manutenzione(nome_file):
    lista_manutenzioni = []
    with open(nome_file, 'r', encoding='utf-8') as f:

        for line in f:
            campi = line.rstrip().split(',')
            dt = campi[1].split('/')
            data = dt[2] + '0' + dt[1] + dt[0]

            manutenzione = {'lavoro': campi[0],
                            'data': data,
                            'data_stampa': campi[1],
                            'prezzo': int(campi[2])}
            lista_manutenzioni.append(manutenzione)

    return lista_manutenzioni


def trova_parametro_prezzi(diz_p, l_manutenzioni):
    l_diz = []

    if diz_p['parametro'] == 'a':
        print(f"Le operazioni effettuate prima del {diz_p['data_stampa']} sono:\n")
        for manutenzione in l_manutenzioni:
            if diz_p['data'] >= manutenzione['data']:
                dizionario = {'data': manutenzione['data'],
                              'data_stampa': manutenzione['data_stampa'],
                              'prezzo': manutenzione['prezzo'],
                              'lavoro': manutenzione['lavoro']}
                l_diz.append(dizionario)

    if diz_p['parametro'] == 'p':
        print(f"Le operazioni effettuate dopo del {diz_p['data_stampa']} sono:\n")
        for manutenzione in l_manutenzioni:
            if diz_p['data'] <= manutenzione['data']:
                dizionario = {'data': manutenzione['data'],
                              'data_stampa': manutenzione['data_stampa'],
                              'prezzo': manutenzione['prezzo'],
                              'lavoro': manutenzione['lavoro']}
                l_diz.append(dizionario)


    for diz in sorted(l_diz, key=itemgetter('data')):
        print(f"{diz['lavoro']} in data {diz['data_stampa']} costo {diz['prezzo']}")

    massimo = max(l_diz, key=itemgetter('prezzo'))
    print(f"\nLa manutenzione più costosa da effetuare è {massimo['lavoro']} in data {massimo['data_stampa']} "
          f"costo {massimo['prezzo']}")

def main():
    diz_parametri = leggi_parametri('parametri.txt')
    #print(diz_parametri)
    lista_manutenzioni = leggi_manutenzione('manutenzione.txt')
    #print(lista_manutenzioni)
    trova_parametro_prezzi(diz_parametri, lista_manutenzioni)




main()
