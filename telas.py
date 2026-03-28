def tela(abrir:str,fechar="",max=False):
    '''Função criada para auxiliar no gerenciamento de telas no QtDesigner 
    
    Use com a função lambda: e adicione variaveis que recebe as telas que desejas abrir e fechar
    e se quiser que a tela aberta seja maximizada:
    
    Args:
        abrir (str): Variavel que recebe a tela que desejas abrir
        fechar (str): Variavel que recebe a tela que desejas fechar (se não desejar fechar uma tela basta não adicionar nada)
        max (bool): No caso de desejar abrir a tela ja maximizada
    
    EX: lambda: tela(tela_abrir,tela_fechar,Maximizar)'''
    try:
        if max==True:
            abrir.showMaximized()
        else:
            abrir.show()
    except Exception as e:
        print(f"Não foi possivel Abrir a tela! ERRO: {e}")
    try:
        if fechar!="":
            fechar.close()
        else:
            pass
    except Exception as e:
        print(f"Não foi possivel Fechar a tela! ERRO: {e}")

