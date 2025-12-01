import random
import sys
from time import sleep
import os

def Clean():
  clear = "cls" if os.name == "nt" else "clear"
  os.system(clear)

tipoDeMunição = [True,False]
Player = 2
Ele = 2
pente = []

def ColocarMunicao():
  global pente
  
  qntMunicao = random.randint(2,6)

  while len(pente) < qntMunicao:
    pente.append(random.choice(tipoDeMunição))

  qntVerdadeira = pente.count(True)
  qntFalsas = pente.count(False)

  print("\n========================================")
  print("        RECARREGANDO O TAMBOR...        ")
  print("========================================")
  sleep(2)
  print(f"Munição: {qntVerdadeira} VERDADEIRAS  |  {qntFalsas} FALSAS")
  print("----------------------------------------\n")
  sleep(2)


def ChecarSeTemMunicao():
  if len(pente) == 0:
    print("\n[!] O pente está vazio...")
    sleep(1)
    ColocarMunicao()

def ChecarSeTemVidas():
  print(f"\n   STATUS:  Você [{Player} HP]  vs  Ele [{Ele} HP]")
  sleep(1)
  
  if Player == 0:
    print("\n\n>>> VOCÊ MORREU! FIM DE JOGO. <<<")
    sys.exit()
  elif Ele == 0:
    print("\n\n>>> O ELE CAIU! VOCÊ GANHOU! <<<")
    sys.exit()
  else:
    return


def Atirar(pessoaQueVaiReceberOTiro):
  global Player, Ele
  ChecarSeTemMunicao()
  
  print(f"\n> Apontando a arma para: {pessoaQueVaiReceberOTiro.upper()}...")
  sleep(2)
  print("...Gatilho apertado...")
  sleep(1.5)

  if pente[0] == False:
    pente.pop(0)
    print("\n>> CLICK! ... O cartucho era FALSO!")
    sleep(1)
    
    if pessoaQueVaiReceberOTiro == "player":
      ChecarSeTemVidas()
      VezPlayer()
    else:
      ChecarSeTemVidas()
      VezDoEle()
  else:
    print("\n>> BOOOOM! ... O cartucho era VERDADEIRO!")
    pente.pop(0)
    sleep(1)
    
    if pessoaQueVaiReceberOTiro == "player":
      Player -= 1
      ChecarSeTemVidas()
      VezPlayer()
    else:
      Ele -= 1
      ChecarSeTemVidas()
      VezDoEle()


def SeAtirar(pessoaQueVaiAtirar):
  global Player, Ele
  ChecarSeTemMunicao()
  
  print(f"\n> {pessoaQueVaiAtirar.upper()} colocou a arma na própria cabeça...")
  sleep(2)
  print("...Respiração suspensa...")
  sleep(1.5)

  if pente[0] == False:
    print("\n>> CLICK! ... Ufa, era FALSO!")
    pente.pop(0)
    sleep(1)

    if pessoaQueVaiAtirar == "ele":
      ChecarSeTemVidas()
      print("\n(Ele joga novamente por sorte)")
      sleep(2)
      VezDoEle()
    else:
      ChecarSeTemVidas()
      print("\n(Você joga novamente por sorte)")
      sleep(2)
      VezPlayer()
    
  else:
    print("\n>> BOOOOM! ... Era VERDADEIRO")
    pente.pop(0)
    sleep(1)

    if pessoaQueVaiAtirar == "ele":
      Ele -= 1
      ChecarSeTemVidas()
      VezPlayer()
    else:
      Player -= 1
      ChecarSeTemVidas()
      VezDoEle()


def VezPlayer():
  print("\n=========================")
  print("        SUA VEZ")
  print("=========================")
  sleep(0.5)
  try:
      escolha = int(input("1 - Atirar em si mesmo (Risco)\n2 - Atirar nele (Ataque)\n\n> Escolha: "))
  except ValueError:
      print("\n[!] Digite apenas 1 ou 2.")
      sleep(1)
      VezPlayer()
      return

  if escolha == 1:
    SeAtirar("player")
  elif escolha == 2:
    Atirar("ele")
  else:
    print("\n[!] Escolha invalida")
    sleep(1)
    VezPlayer()


def VezDoEle():
  print("\n=========================")
  print("       VEZ DELE")
  print("=========================")
  sleep(2)
  print("Ele está pensando...")
  sleep(2)

  atirar = random.choice(["player", "ele"])
  if pente.count(True) > pente.count(False):
    atirar = "player"
  if atirar == "player":
    Atirar("player")
  else:
    SeAtirar("ele")


def Partida():
  ColocarMunicao()
  VezPlayer()

Clean()
Partida()