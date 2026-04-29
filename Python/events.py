import docker
import datetime
import requests

#AQUI ESTAMOS DIRENCIONANDO ONDE ELE VAI ESCUTAR E A PORTA
client = docker.DockerClient(base_url='tcp://127.0.0.1:2375')
webhook_url = ""

#ESTAMOS SETANDO OS EVENTOS QUE QUEREMOS QUE SEJA EXEBIDOS
for event in client.events(decode=True, filters={"event": "die"}):
    container_id = event["id"]
    container_name = event["Actor"]["Attributes"]["name"] #como fica dentro de subpastas e necessario passar o caminho completo
    epoch_time = event["time"]
    date_time = datetime.datetime.fromtimestamp(epoch_time) #aqui ele já converte o timetamp

    #vamos gerar o payload para enviar os dados para api do discord
    payload = {"content": "O container %s com ID:(%s) foi finalizado às %s" % (container_name, container_id, date_time)}

    print (payload)
    requests.post(webhook_url, data=payload)
