#!/usr/bin/env python3
import requests
import json

def test_api():
    url = "http://localhost:5000/api/enviar"
    
    # Dados de teste
    data = {
        'estado': 'SP',
        'cidade': 'São Paulo',
        'unidade': 'Águas do Rio',
        'descricao': 'Teste de ocorrência',
        'latitude': '-23.5505',
        'longitude': '-46.6333'
    }
    
    try:
        print("Testando API...")
        response = requests.post(url, data=data, timeout=10)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ API funcionando corretamente!")
        else:
            print("❌ Erro na API")
            
    except requests.exceptions.ConnectionError:
        print("❌ Não foi possível conectar ao servidor")
    except Exception as e:
        print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    test_api()

