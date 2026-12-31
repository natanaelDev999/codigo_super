# biblioteca para a janela
import glfw
# biblioteca para o desenho
from OpenGL.GL import *
# biblioteca para dados
import numpy as np
# para o uso de ponteiros
import ctypes
# biblioteca para matemática matricial e vetorial
import pyrr
# biblioteca para matemática básica com ângulos
import math
#  biblioteca matemática especializada para OpenGL
#  import glm
# biblioteca para aleatoriedade
import random
# biblioteca para trabalhar com listas
import LibraryVectorNatan as lvn
# biblioteca para manipulação do terminal
import os
# biblioteca para tempo
import time
# biblioteca para música
import pygame
# biblioteca para criação e manipulação de threads
import threading
# biblioteca para uso de json
import json

#música
def musica():
    pygame.init()
    pygame.mixer.music.load('music_opengl24.mp3')
    pygame.mixer.music.play(-1)
    pygame.event.wait()
def toca_musica_fundo():
    thread1 = threading.Thread(target=musica,daemon=True)
    thread1.start()
#
def cria_esfera(raioA, posA, cont, raioCorP, corP,
                ativ, ini: int, tipo, angAnel,totNAneis=False):
    global instancia_principal
    vertices = []
    ebo = []

    coluna = 0
    linha = 0
    if tipo[0] != 6 and tipo[0] != 7:
        coluna = 30
        linha = 30
    else:
        coluna = 8
        linha = 8
        if tipo[0] == 7:
            coluna = 4
            linha = 4
    # esfera
    for c in range(cont):
        pos = posA[c]
        raio = raioA[c]
        tamanhoInv = 1.0 / raio

        inicio = len(vertices)
        cor = corP[c]
        for i in range(coluna+1):
            phi = math.pi * i / coluna

            for j in range(linha + 1):
                theta = 2 * math.pi * j / linha
                seno_phi = math.sin(phi)
                cosseno_phi = math.cos(phi)
                cosseno_theta = math.cos(theta)
                seno_theta = math.sin(theta)

                x2 = raio * seno_phi * cosseno_theta
                y2 = raio * cosseno_phi
                z2 = round(raio * seno_phi * seno_theta, 3)
                x_m = 0
                y_m = 0
                z_m = 0
                if tipo[0] != 3:
                    x_m = instancia_principal.random()/2
                    y_m = instancia_principal.random()/2
                    z_m = instancia_principal.random()/2
                elif tipo[0] == 6:
                    x_m = instancia_principal.randint(75000,95000)
                    y_m = instancia_principal.randint(75000,95000)
                    z_m = instancia_principal.randint(75000,95000)
                elif tipo[0] == 7:
                    x_m = instancia_principal.random() / 2
                    y_m = instancia_principal.random() / 2
                    z_m = instancia_principal.random() / 2
                elif tipo[0] == 1:
                    x_m = instancia_principal.random() * 5000
                    y_m = instancia_principal.random() * 5000
                    z_m = instancia_principal.random() * 5000
                else:
                    x_m = instancia_principal.random() / 100
                    y_m = instancia_principal.random() / 100
                    z_m = instancia_principal.random() / 100
                # n = ((p - 10)*c)*(-1) cálculo para adquirir a normal de um vértice de uma esfera
                # fórmula acima minha
                # fórmula que encontrei abaixo
                normal = lvn.multiplica_vetores([x2, y2, z2], [tamanhoInv, tamanhoInv, tamanhoInv])
                if tipo[0] == 1:
                    if (x2 ** 2) + (y2 ** 2) + (z2 ** 2) > raio ** 2:
                        vertices.append([x2, y2, z2,
                                         cor[0] + (x_m / 2) * .75,
                                         cor[1] + (y_m / 2) * .75,
                                         cor[2] + (z_m / 2) * .75,
                                         normal[0] + x_m, normal[1] + y_m, normal[2] + z_m,
                                         pos[0] - x_m, pos[1] - y_m, pos[2] - z_m, tipo[0], tipo[1], tipo[2]])
                    else:
                        vertices.append([x2, y2, z2,
                                         cor[0] + x_m * .75,
                                         cor[1] + y_m * 2.75,
                                         cor[2] + z_m * 1.75,
                                         normal[0] + x_m, normal[1] + y_m, normal[2] + z_m,
                                         pos[0] - x_m, pos[1] - y_m, pos[2] - z_m, tipo[0], tipo[1], tipo[2]])
                #
                elif tipo[0] == 6:
                    vertices.append([x2 + x_m, y2 + y_m, z2 + z_m,
                                         cor[0],
                                         cor[1],
                                         cor[2],
                                         normal[0] + x_m, normal[1] + y_m, normal[2] + z_m,
                                         pos[0], pos[1], pos[2], tipo[0], tipo[1],
                                         tipo[2]])
                elif tipo[0] == 7:
                    vertices.append([x2 + x_m, y2 + y_m, z2 + z_m,
                                         cor[0],
                                         cor[1],
                                         cor[2],
                                         normal[0] + x_m, normal[1] + y_m, normal[2] + z_m,
                                         pos[0], pos[1], pos[2], tipo[0], tipo[1], tipo[2]])
                else:
                    vertices.append([x2, y2, z2,
                                         cor[0] + x_m * .75,
                                         cor[1] + y_m * .75,
                                         cor[2] + z_m * .75,
                                         normal[0] + x_m, normal[1] + y_m, normal[2] + z_m,
                                         pos[0] - x_m, pos[1] - y_m, pos[2] - z_m, tipo[0], tipo[1], tipo[2]])
                # vertices.append([x2, y2, z2,
                #                  0,
                #                  0.75 + y_m,
                #                  0 + z_m * 150,  # aumenta ou diminui a quantidade de água
                #                  normal[0], normal[1], normal[2],
                #                  pos[0] - x_m, pos[1] - y_m, pos[2] - z_m])

                # if math.dist(lvn.subtrai_vetores([x2,y2,z2],[x_m,y_m,z_m]),pos) < raio:
                #     print(math.dist(lvn.subtrai_vetores([x2,y2,z2],[x_m,y_m,z_m]),pos))
                #     # vertices.append([x2, y2, z2,
                #     #                  0, 0.75 + y_m, 0 + z_m * 150,
                #     #                  normal[0], normal[1], normal[2],
                #     #                  pos[0] - x_m, pos[1] - y_m, pos[2] - z_m])
                #     vertices.append([x2,y2,z2,
                #                      0,0.5,1.-math.dist(lvn.subtrai_vetores([x2,y2,z2],[x_m,y_m,z_m]),pos),
                #                      normal[0], normal[1], normal[2],
                #                      pos[0] - x_m, pos[1] - y_m, pos[2] - z_m])
                # else:
                #     vertices.append([x2, y2, z2,
                #                      1, 0, 0,
                #                      normal[0], normal[1], normal[2],
                #                      pos[0] - x_m, pos[1] - y_m, pos[2] - z_m]
        for i in range(coluna):
            for j in range(linha):
                k1 = inicio + i * (linha + 1) + j
                k2 = k1 + linha + 1
                ebo.append([k1 + ini, k2 + ini, k1 + 1 + ini])
                ebo.append([k1 + 1 + ini, k2 + ini, k2 + 1 + ini])
                # if i == 0:
                #     ebo.append([k1+1,k2,k1]
    # aneis
    if totNAneis == False:
        return [vertices, ebo]
    for c in range(cont):
        ativacao = ativ[c]
        if ativacao == False:
            continue
        centro = posA[c]
        raio = raioA[c]
        inicio = len(vertices)
        cor = raioCorP[c]
        angulo = angAnel[c]
        tamanho_anel = instancia_principal.random()+.5
        for d in range(0, 1):
            for i in range(0, 50):
                ang = 0 + (i / float(50 - 1) * (360 - 0))
                rad = math.radians(ang)
                cosseno_rad = math.cos(rad)

                raio_externo = raio * 1.25 * 2.25 * tamanho_anel
                raio_interno = raio_externo * 1.25

                x2 = raio_externo * cosseno_rad
                z2 = round(raio_externo * math.sin(rad),2)
                y2 = 0
                # inclinação
                if angulo != 0:
                    y2 = (raio_externo * 1.5) * cosseno_rad / angulo
                else:
                    y2 = (raio_externo * 1.5) * cosseno_rad / 2
                vertices.append([x2, y2, z2,
                                 cor[0]/2, cor[1]/2, cor[2]/2,
                                 0, 0, 1,
                                 centro[0], centro[1], centro[2],
                                 tipo[0], tipo[1], tipo[2]])

                x2 = raio_interno * cosseno_rad
                z2 = raio_interno * math.sin(rad)
                y2 = 0
                # inclinação
                if angulo != 0:
                    y2 = (raio_interno * 1.5) * cosseno_rad / angulo
                else:
                    y2 = (raio_interno * 1.5) * cosseno_rad / 2
                vertices.append([x2, y2, z2,
                                 cor[0], cor[1], cor[2],
                                 0, 0, 1,
                                 centro[0], centro[1], centro[2],
                                 tipo[0], tipo[1], tipo[2]])
        for i in range(50):
            proximo_i = (i + 1) % 50

            int_atual = inicio + (i * 2)
            ext_atual = inicio + (i * 2) + 1

            int_prox = inicio + (proximo_i * 2)
            ext_prox = inicio + (proximo_i * 2) + 1

            ebo.append([int_atual + ini, ext_atual + ini, ext_prox + ini])
            ebo.append([int_atual + ini, ext_prox + ini, int_prox + ini])

            ebo.append([int_atual + ini, ext_prox + ini, ext_atual + ini])
            ebo.append([int_atual + ini, int_prox + ini, ext_prox + ini])

    return [vertices, ebo]
##################################################
#            FUNÇÕES DE INICIALIZAÇÃO
def normaliza_glm_converte_pyrr(vetor):
    vetor = pyrr.vector.normalise(vetor)
    return vetor

def gera_nome(instancia):
    global silabas
    return instancia.choice(silabas) + instancia.choice(silabas) + instancia.choice(silabas)

def gera_especie(instacia):
    return instacia.choice(['felinos', 'crustáceos', 'reptilianos']) + ' ' + instacia.choice(['pretos', 'amarelos', 'brancos']) +' ' + instacia.choice(['encouraçados', 'lisos', 'peludos'])
def gera_material(instancia):
    return instancia.choice(['condrito','pedregoso','metálico'])
###################################################
#        NUVENS DE POEIRA DE POEIRA CÓSMICA
def gera_dados_poeira_cosmica(pos_estrela,inicio):
    global posNuvemPoeira,raiosNuvemPoeira,corNuvemPoeira
    instancia_nuvems = random.Random()
    # informações das nuvens
    for v in range(instancia_nuvems.randint(20,30)):
        quantidade_nuvens = instancia_nuvems.randint(2500,3500)
        pos_nuvem = lvn.soma_vetores(
            [instancia_nuvems.randint(-650975, 650975)+500, instancia_nuvems.randint(-650975, 650975)+500,
             instancia_nuvems.randint(-650975, 650975)+500], pos_estrela)
        for c in range(quantidade_nuvens):
            instancia_particula = random.Random()
            posNuvemPoeira.append(lvn.soma_vetores(pos_nuvem,[instancia_particula.randint(-54900,55130)+c+instancia_particula.choice([50,25,75,75,75])*instancia_particula.randint(2,8),
                                                              instancia_particula.randint(-54900,55130)+c*instancia_particula.choice([50,25,25,25,75])*instancia_particula.randint(2,8),
                                                              instancia_particula.randint(-54900,55130)+c*50*instancia_particula.randint(2,8)]))
            raiosNuvemPoeira.append(random.randint(200,700))
            corNuvemPoeira.append([random.uniform(0.6,0.9),random.uniform(0.4,0.7),random.uniform(0.6,0.9)])
    dados_nuvem = cria_esfera(raiosNuvemPoeira,posNuvemPoeira,len(posNuvemPoeira),[],corNuvemPoeira,[],inicio,[7,7,7],[],False)
    return [dados_nuvem[0],dados_nuvem[1]]
###################################################
#                    ASTEROIDES
def gera_posicao_asteroides(posEstrela,inicio):
    global posAtr,RaioAtr,nomeAtr,materialAtr
    instancia_asteroides = random.Random()
    # informação dos asteroides
    pos_asteroides = []
    cor_asteroides = []
    tamanho_asteroides = []
    #
    quant = instancia_asteroides.randint(100,150)
    for a in range(quant):
        # Instância para cada asteroide(atualização)
        # informações do asteroide
        instancia_asteroide = random.Random()
        pos_asteroide = lvn.soma_vetores([instancia_asteroide.randint(-200975,200975),instancia_asteroide.randint(-200975,200975),instancia_asteroide.randint(-200975,200975)],posEstrela)
        tamanho_asteroide =instancia_asteroide.randint(50,900)
        nome_asteroide = gera_nome(instancia_asteroide)
        material_asteroide = gera_material(instancia_asteroide)
        pos_asteroides.append(pos_asteroide)
        cor_asteroides.append([0.20+instancia_asteroide.uniform(0.3,0.5),0.2+instancia_asteroide.uniform(0.3,0.5),
                               0.2+instancia_asteroide.uniform(0.3,0.5)])
        tamanho_asteroides.append(tamanho_asteroide)
        # dados para colisão, e mineração
        posAtr.append(pos_asteroide)
        nomeAtr.append(nome_asteroide)
        RaioAtr.append(tamanho_asteroide)
        materialAtr.append(material_asteroide)
    dados_asteroides = cria_esfera(tamanho_asteroides,pos_asteroides,quant,[],cor_asteroides,[],inicio,[6,6,6],[])
    return [dados_asteroides[0],dados_asteroides[1]]
#####################################################
vertices= faces= quantidade_vertices= quantidade_faces= posP= raiosP= posE= raiosE= posSN= raiosSN= nomeP = especieP =populacaoP=raiosAt= []
# asteroides
posAtr=[]
RaioAtr=[]
nomeAtr = []
materialAtr = []
# nuvens de poeira cósmica
posNuvemPoeira = []
raiosNuvemPoeira = []
corNuvemPoeira = []
# nome da estrela
nomeE =''
# síbalas para criação de nome para os planetas e estrelas
silabas = ['va','ve','vi','vo','vu','ta','te','ti','to','tu','sa','se','si','so','su','ca','ce','ci','co','cu','vac','vec','voc','c',
       'a','e','i','o','u','tri','tre','la','le','li','lo','lu','tho','the','r',"'"]
# variáveis
vao_id = 0
shader_program_id = 0
camera_visao = None
campo_visao = 50
quadro = 0
# endereço de informs
id_uniform_projecao = 0
id_uniform_cor_luz = 0
id_uniform_pos_luz = 0
id_uniform_quadro = 0
# ângulo para rotação
angulo_y = 0
angulo_x = 0
angulo_z = 0
# chunks
medida_chunk = 350000
# jogo
jogo_ativo = True
# nave
camera_posicao = pyrr.Vector3([0.0, 0.0,175_000])
camera_cima = pyrr.Vector3([0.0, 1.0, 0.0])
velocidade_nave = 0.
max_velocidade = 100.0
peso_nave = 20
pitch = 0
yaw = -90
mov = False
propulsor = -1
quadrante_atual = camera_posicao / pyrr.Vector3([medida_chunk,medida_chunk,medida_chunk])
dinheiro_banco = 0
# nome do sistema planetário atual
instancia_principal = random.Random(quadrante_atual[0]+quadrante_atual[1]+quadrante_atual[2])
nome_sistema_planetario = gera_nome(instancia_principal)
quadrante_atual = [int(round(quadrante_atual[0])),int(round(quadrante_atual[1])),int(round(quadrante_atual[2]))]
combustivel = 100
combustivel_maximo = 100
creditos = 100
colisao_atmosfera = ''
# trata de cargas, em toneladas
produtos_quantidade= {'comida':0,'minérios':0,'têxteis':0,'artigos de luxo':0,'artigos médicos':0,'armas':0,'computadores':0,'robôs':0,'DNA animal modificado':0}
carga_atual = produtos_quantidade["comida"]+ produtos_quantidade["minérios"]+produtos_quantidade['têxteis']+produtos_quantidade['artigos médicos']+produtos_quantidade['armas']+produtos_quantidade['computadores']+produtos_quantidade['robôs']+produtos_quantidade['DNA animal modificado']
carga_maxima = 5
# mapa para facilitar localização no espaço
#####################################################
#            ORGANIZAÇÃO DA MOVIMENTAÇÃO
#                entre sistemas
#1. Mapa e interface para o teletransporte
#2. Calcular distância e o uso do combustível
#   e verificar se é viável
#3. Teletransportar até o sistema escolhido
#(Pode haver problema na geração do sistema)
#####################################################
visualizador_espacial = [[' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' '],
                [' ',' ',' ',' ',' ',' ',' ',' ',' ',' ']]
# mapa para visualização da região Clusteriana da galáxia de Sextariam
mapa_clusteriana = [[1,1,0,1,0,0,0,1,0,0],
                    [0,0,0,0,0,1,0,0,0,0],
                    [0,0,1,0,0,0,1,0,1,0],
                    [1,0,1,0,1,0,0,0,0,0],
                    [0,0,0,1,0,0,1,0,0,0],
                    [0,0,0,0,0,0,0,0,0,0],
                    [0,1,0,0,1,0,0,1,0,0],
                    [0,0,0,1,0,0,1,0,0,0],
                    [1,0,0,0,0,0,0,0,0,1]]
#Visualização da região Clusteriana da galáxia de Sextariam
def visualiza_clusteriana():
    global mapa_clusteriana,quadrante_atual,medida_chunk,camera_posicao,combustivel,instancia_principal,quadro
    os.system('cls')
    print('\033[0;1;45m Galáxia de Sextariam\033[m')
    print('\033[0;1;43m  Região de Clusteriana\033[m')
    print(27*'-')
    print('\033[0;1;42m1 2 3 4 5 6 7 8 9 10\033[m')
    for pos0,c in enumerate(mapa_clusteriana):
        for v in c:
            if v == 0:
                print(f'\033[0;3;44m \033[m',end='\033[0;2;44m \033[m')
            elif v == 1:
                print(f'\033[0;2;43m*\033[m',end='\033[0;2;44m \033[m')
        print(f'\033[0;1;44m{pos0+1}\033[m')
    # recebe dados para movimentar a nave
    y_sistema = int(input('Qual a coordenada vertical do sistema?: '))
    x_sistema = int(input('Qual a coordenada horizontal do sistema?: '))
    #
    if y_sistema-1 < 9 and x_sistema-1 < 10:
        if mapa_clusteriana[y_sistema-1][x_sistema-1] == 1:
            distancia_sistema = math.sqrt((quadrante_atual[0]-x_sistema)**2+(quadrante_atual[2]-y_sistema)**2)
            print(f'\033[0;1;43mDistância: {round(distancia_sistema,2)} anos-luz;\033[0;1;45mCombustível necessário: {round(distancia_sistema*10,2)}\033[m')
            if round(distancia_sistema*10,2) <= combustivel and y_sistema != quadrante_atual[2] and x_sistema != quadrante_atual[0]:
                confirma_teleporte = str(input('Combustível suficiente;Deseja fazer o teletransporte?[S/N]: ')).upper()
                if confirma_teleporte == 'S':
                    interceptacao = instancia_principal.choice([0,0,1,1])
                    if interceptacao == 0:
                        quadro = 0
                        mov_y = y_sistema*medida_chunk
                        mov_x = x_sistema*medida_chunk
                        camera_posicao[0] = mov_x
                        camera_posicao[2] = mov_y+175_000
                        combustivel -= round(distancia_sistema*10,2)
                    else:
                        print('\033[0;1;41mViagem interceptada\033[m')
                        frases_causas = ['O governo não autorizou a viagem','Houve risco de encontro com piratas','Foi interceptado por alguma causa indefinida']
                        print(f'\033[0;1;41mCausa: {instancia_principal.choice(frases_causas)}\033[m')
            else:
                print('\033[0;1;41mCombustível insuficiente!\033[m')
        else:
            print('\033[0;1;41mNão a sistema na região!\033[m')
    else:
        print('\033[0;1;41mCoordenadas invalidas!\033[m')
#
constante_grav = 0.0000674
def cria_sistema(pos,instancia_global):
    # nebulosa informações
    massa = instancia_global.randint(10**65,10**95)
    # cria informações
    quantidade_planetas = instancia_global.randint(1,8)
    # dados do planeta
    planeta_pos = []
    planeta_raio = []
    planeta_cor = []
    planeta_nome = []
    planeta_especie = []
    planeta_populacao = []
    # anéis
    ativ_aneis = []
    cor_aneis = []
    angulo_aneis = []
    # satélites naturais
    satelite_raios = []
    satelite_pos = []
    satelite_cor = []
    # dado da estrela
    raio_e = instancia_global.uniform(6955.9,7585.8)
    quadrante_atual2 = camera_posicao / pyrr.Vector3([medida_chunk, medida_chunk, medida_chunk])
    instancia_nome_estrela = random.Random(quadrante_atual2[0]+quadrante_atual2[1]+quadrante_atual2[2]+max(quadrante_atual2[0],quadrante_atual2[1],quadrante_atual2[2]))
    nome_e = gera_nome(instancia_nome_estrela)
    massa-=raio_e
    for c in range(quantidade_planetas):
        # dados do planeta
        pos_p = [pos[0]+instancia_global.randint(-200975,200975)+((c+raio_e)*5),pos[1]+instancia_global.randint(-200975,200975)+((c+raio_e)*5),pos[2]+instancia_global.randint(-200975,200975)+((c+raio_e)*5)]
        raio_p = instancia_global.uniform(5555.9,6485.8)
        massa_p = 3. * (4.1887902047 * (raio_p) ** 3)
        cor_p = [instancia_global.uniform(0.0,1.0),instancia_global.uniform(0.0,1.0),instancia_global.uniform(0.0,1.0)]
        # anéis
        ativ_a = instancia_global.choice([True,False])
        cor_a = [0.0,instancia_global.uniform(0.0,1.0),instancia_global.uniform(0.0,1.0)]
        angulo = instancia_global.randint(1,10)-c
        # satélites naturais
        ativ_sate = instancia_global.choice([True, False])
        if ativ_sate == True:
            quant_sate = instancia_global.randint(1, 2)
            for v in range(quant_sate):
                pos_s = lvn.soma_vetores(pos_p,
                                         [raio_p + instancia_global.uniform(-30000,30000)+(v)*8, raio_p + instancia_global.uniform(-30000,30000)+(v)*8, raio_p + instancia_global.uniform(-30000,30000)+(v)*8])
                raio_s = instancia_global.uniform(2500.0, 3058.5)
                cor_s = [instancia_global.uniform(0.0,1.0),instancia_global.uniform(0.0,1.0),instancia_global.uniform(0.0,1.0)]
                massa_s = 3. * (4.1887902047 * (raio_s) ** 3)
                massa_p += massa_s
                if math.sqrt((pos_p[0]-pos_s[0])**2+(pos_p[1]-pos_s[1])**2+(pos_p[2]-pos_s[2])**2) > raio_p:
                    satelite_raios.append(raio_s)
                    satelite_pos.append(pos_s)
                    satelite_cor.append(cor_s)
        #
        if massa-massa_p > 0:
            gera_nome_planeta = random.Random(pos_p[0]+pos_p[1]+pos_p[2])
            nome = gera_nome(gera_nome_planeta)
            populacao = gera_nome_planeta.randint(1,10)

            planeta_populacao.append(populacao)
            planeta_especie.append(gera_especie(gera_nome_planeta))
            planeta_nome.append(nome)
            planeta_pos.append(pos_p)
            planeta_raio.append(raio_p)
            planeta_cor.append(cor_p)
            ativ_aneis.append(ativ_a)
            cor_aneis.append(cor_a)
            angulo_aneis.append(angulo)
            massa-=massa_p
    return {'planetas':[planeta_pos, planeta_raio, planeta_cor, ativ_aneis,cor_aneis,angulo_aneis,planeta_nome,planeta_especie,planeta_populacao],'estrela':[[pos],
            [raio_e],[[.75+instancia_global.uniform(0.12,0.25),.5+instancia_global.uniform(0.12,0.20),0]],nome_e],
            'satelites':[satelite_pos,satelite_raios,satelite_cor]}
#################################################################################################
def cria_precos(pos_p):
    global quadrante_atual
    instancia_preco_planeta = random.Random(pos_p[0]+pos_p[1]+pos_p[2])
    precos_compra =[]
    produtos = ['comida','minérios','têxteis','artigos de luxo','artigos médicos','armas','computadores','robôs','DNA animal modificado']
    precos_produtos_compras = [instancia_preco_planeta.randint(3, 9),instancia_preco_planeta.randint(20, 80),instancia_preco_planeta.randint(15,25),instancia_preco_planeta.randint(190,260),random.randint(20,55),
                               instancia_preco_planeta.randint(100,170),instancia_preco_planeta.randint(150,230),instancia_preco_planeta.randint(180,240),instancia_preco_planeta.randint(100,175)]
    precos_produtos_vendas = []
    #
    for v in range(len(precos_produtos_compras)):
        precos_produtos_vendas.append(instancia_preco_planeta.randint(precos_produtos_compras[v]-int(precos_produtos_compras[v]/2),precos_produtos_compras[v]))
    #
    quantidade_produtos = []
    for c in range(len(produtos)):
        quantidade_produtos.append(instancia_preco_planeta.randint(0,15))
    for pos0,c in enumerate(produtos):
        precos_compra.append([c,precos_produtos_compras[pos0],quantidade_produtos[pos0],precos_produtos_vendas[pos0]])
    return precos_compra
# função para comércio
def comercio(ind_p):
    global combustivel,combustivel_maximo,creditos,produtos_quantidade,carga_atual,populacaoP,dinheiro_banco,carga_atual
    # preço dos produtos
    preco_compra = cria_precos(posP[ind_p])
    # limpa terminal
    os.system('cls')
    print('\033[0;1;45mAcoplação ao hangar feita com sucesso\033[m')
    abastece = str(input('\033[0;1;43mDeseja abastecer seu combustível?(s/n): \033[m')).upper()
    if abastece == 'S':
        if creditos >=  int((combustivel_maximo-combustivel)/2):
            creditos -= int((combustivel_maximo-combustivel)/2)
            combustivel = combustivel_maximo
    massa_planeta = 3. * (4.1887902047 * (raiosP[ind_p]) ** 3)
    print(f'\033[0;1;44mMassa do planeta: {massa_planeta}\033[m')
    print(f'\033[0;1;45mRaio do planeta: {raiosP[ind_p]:.1f}\033[m')
    print(f'\033[0;1;42mNome do planeta:{nomeP[ind_p]}\033[m')
    print(f'\033[0;1;43mColônias de {especieP[ind_p]}\033[m')
    print(f'\033[0;1;46mPopulação: {populacaoP[ind_p]} b\033[m')
    #
    time.sleep(3)
    #
    print('\033[0;1;43mPreço dos produtos\033[m')
    for pos0,v in enumerate(preco_compra):
        print(f'\033[0;1;45mLote:{pos0+1};Produto:{v[0]};Disponível:{v[2]};\033[0;1;42mPreço compra:{v[1]};\033[0;1;43mPreço venda:{v[3]}\033[m')
    #
    # compra de produtos
    while True:
        lote_desejado = int(input('Qual o lote do produto que deseja comprar(999 se não deseja comprar): '))
        if lote_desejado != 999 and lote_desejado <= len(preco_compra):
            quantidade_produto = int(input('Qual a quantidade do produto em toneladas: '))
            #
            if quantidade_produto <= preco_compra[lote_desejado-1][2] and preco_compra[lote_desejado-1][2]-quantidade_produto >= 0:
                produtos_quantidade_teste = produtos_quantidade.copy()
                produtos_quantidade_teste[preco_compra[lote_desejado-1][0]] = quantidade_produto
                carga_atual_teste = produtos_quantidade_teste["comida"]+ produtos_quantidade_teste["minérios"]+produtos_quantidade_teste['têxteis']+produtos_quantidade_teste['artigos médicos']+produtos_quantidade_teste['armas']+produtos_quantidade_teste['computadores']+produtos_quantidade_teste['robôs']+produtos_quantidade_teste['DNA animal modificado']
                valor_creditos = quantidade_produto*preco_compra[lote_desejado-1][1]
                print(f'\033[0;1;43mValor total: {valor_creditos}\033[m')
                #
                if carga_atual_teste <= carga_maxima and valor_creditos <= creditos:
                    creditos -= valor_creditos
                    produtos_quantidade = produtos_quantidade_teste
                    carga_atual = carga_atual_teste
                    preco_compra[lote_desejado-1][2] -= quantidade_produto
        else:
            break
        os.system('cls')
        for pos0, v in enumerate(preco_compra):
            print(
                f'\033[0;1;45mLote:{pos0 + 1};Produto:{v[0]};Disponível:{v[2]};\033[0;1;42mPreço compra:{v[1]};\033[0;1;43mPreço venda:{v[3]}\033[m')
    #
    # venda de produtos
    while True:
        lote_desejado = int(input('Qual o lote do produto que deseja vender(999 se não deseja vender): '))
        if lote_desejado != 999 and lote_desejado <= len(preco_compra):
            quantidade_produto = int(input('Qual a quantidade do produto em toneladas: '))
            if quantidade_produto <= produtos_quantidade[preco_compra[lote_desejado-1][0]]:
                valor_creditos = quantidade_produto * preco_compra[lote_desejado-1][3]
                creditos += valor_creditos
                produtos_quantidade[preco_compra[lote_desejado-1][0]] -= quantidade_produto
                preco_compra[lote_desejado-1][2]+= quantidade_produto
        else:
            break
        os.system('cls')
        for pos0, v in enumerate(preco_compra):
            print(
                f'\033[0;1;45mLote:{pos0 + 1};Produto:{v[0]};Disponível:{v[2]};\033[0;1;42mPreço compra:{v[1]};\033[0;1;43mPreço venda:{v[3]}\033[m')
    instancia_planeta = random.Random()
    roubo = instancia_planeta.choice([0, 0, 0, 1])
    if roubo == 1:
        print('\033[0;1;41mVocê foi roubado!\033[m')
        creditos -= int(creditos/10)
    # sistema de banco
    print('\033[33;1;42m---- BANCO REPUBLICANO ----\033[m')
    print(f'\033[0;1;43mDinheiro no banco: {dinheiro_banco}\033[m')
    retirar = str(input('Deseja retirar algum dinheiro do banco?[s/n]: ')).upper()
    if retirar == 'S':
        quantidade = int(input('Quantos créditos?: '))
        if quantidade <= dinheiro_banco:
            creditos += quantidade
            dinheiro_banco -= quantidade
    inserir = str(input('Deseja guardar algum dinheiro no banco?[s/n]: ')).upper()
    if inserir == 'S':
        quantidade = int(input('Quantos créditos?: '))
        if quantidade <=creditos:
            dinheiro_banco += quantidade
            creditos -= quantidade
    #
    time.sleep(6.0)
    carga_atual = produtos_quantidade["comida"] + produtos_quantidade["minérios"] + produtos_quantidade['têxteis'] + \
                  produtos_quantidade['artigos médicos'] + produtos_quantidade['armas'] + produtos_quantidade[
                      'computadores'] + produtos_quantidade['robôs'] + produtos_quantidade['DNA animal modificado']
    os.system('cls')
    interface_terminal_nave()
# temporizador
def temporizador(fim):
    sprite1 = r'''        
        _____
     __|  ___|
   _|  __|
  |  _|\
_| _| \ \
| |    \ \
|_|     \ \
         \ \
          |__|

    '''
    sprite2 = r'''
     ______
 ___/ _____ \___
/____/ | | \____\
       | |
       | |
       | |
       | |
      |___|

'''
    sprite3 = r'''
 _____
|___  |__
    |__  |_
      /|_  |__
     / / |__  |
    / /     | |
   / /      |_|
  / /        
|__|
    '''
    momento_rotacao = 1
    momento_picareta = 1
    for p in range(1,fim):
        for c in range(0,8):
            if momento_rotacao == 1:
                print('\033[33;1;43mextraindo[|]\033[m')
                momento_rotacao += 1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 2:
                print('\033[33;1;43mextraindo[/]\033[m')
                momento_rotacao+= 1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 3:
                print('\033[33;1;43mextraindo[-]\033[m')
                momento_rotacao+= 1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 4:
                print('\033[33;1;43mextraindo[\]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 5:
                print('\033[33;1;43mextraindo[|]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 6:
                print('\033[33;1;43mextraindo[/]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 7:
                print('\033[33;1;43mextraindo[-]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 8:
                print('\033[33;1;43mextraindo[\]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
            elif momento_rotacao == 9:
                print('\033[33;1;43mextraindo[|]\033[m')
                momento_rotacao+=1
                # animação da picareta
                if momento_picareta == 1:
                    print(sprite1)
                    momento_picareta += 1
                elif momento_picareta == 2:
                    print(sprite2)
                    momento_picareta += 1
                elif momento_picareta == 3:
                    print(sprite3)
                    momento_picareta = 1
                time.sleep(0.5)
                os.system('cls')
                momento_rotacao = 1
# função para mineração
def mineracao(ind_asteroides,tipo_astro_minerado):
    global combustivel,RaioAtr,camera_posicao,mov,carga_atual,carga_maxima
    massa_asteroide = 3. * (4.1887902047 * (RaioAtr[ind_asteroides]) ** 3)
    print(f'\033[0;1;42mNome do {tipo_astro_minerado}:{nomeAtr[ind_asteroides]}\033[m')
    print(f'\033[0;1;45mRaio do  {tipo_astro_minerado}: {RaioAtr[ind_asteroides]:.1f}\033[m')
    print(f'\033[0;1;44mMassa do  {tipo_astro_minerado}: {massa_asteroide}\033[m')
    print(f'\033[0;1;43mTipo do material do  {tipo_astro_minerado}: {materialAtr[ind_asteroides]}\033[m')
    # MINERAÇÃO
    confirma_extracao = str(input(f'Deseja extrair minérios do  {tipo_astro_minerado}(S/N): ')).upper()
    if confirma_extracao == 'S':
        quantidade = int(input('Deseja extrair quanto: '))
        if carga_atual+quantidade <= carga_maxima:
            temporizador(quantidade*5)
            produtos_quantidade['minérios'] += quantidade
            carga_atual = produtos_quantidade["comida"] + produtos_quantidade["minérios"] + produtos_quantidade[
                'têxteis'] + produtos_quantidade['artigos médicos'] + produtos_quantidade['armas'] + \
                                produtos_quantidade['computadores'] + produtos_quantidade['robôs'] + \
                                produtos_quantidade['DNA animal modificado']
    #
    time.sleep(6.0)
    os.system('cls')
    # retira a nave de perto
    mov = False
    vetor_saida = lvn.divide_vetores(lvn.subtrai_vetores(posAtr[ind_asteroides], camera_posicao), [2, 2, 2])
    camera_posicao = lvn.subtrai_vetores(camera_posicao, vetor_saida)
    interface_terminal_nave()
################################################################################################
# gravidade(aplica a gravidade)
def gravidade(pos, raio):
    global peso_nave, camera_posicao, velocidade_nave, constante_grav
    for pos0, r in enumerate(raio):
        # volume 4/3Pi*R³
        massa_planeta = 3. * (4.1887902047 * (r) ** 3)
        # G*g¹*g²/r^2
        camera_correta = lvn.multiplica_vetores(camera_posicao, [-1, -1, -1])
        dist = math.sqrt((pos[pos0][0]-camera_correta[0])**2+( pos[pos0][1]-camera_correta[1])**2+(pos[pos0][2]-camera_correta[2])**2) ** 2
        forca_dir = lvn.normaliza_vetor(lvn.subtrai_vetores(pos[pos0], camera_posicao))
        forca_modulo = constante_grav * peso_nave * massa_planeta / dist
        forca = pyrr.Vector3(lvn.multiplica_vetores(forca_dir, [forca_modulo, forca_modulo, forca_modulo]))
        camera_posicao = camera_posicao + forca


#
# colisão
# função para colisão de asteroides
def colisao_asteroides():
    global camera_posicao,posAtr,RaioAtr,velocidade_nave
    colisao =True
    for pos0,posu in enumerate(posAtr):
        # decide qual a verificação de colisão segundo a orientação da nave em relação ao asteroide
        if math.sqrt((posu[0] - camera_posicao[0]) ** 2 + (posu[1] - camera_posicao[1]) ** 2 + (
                posu[2] - camera_posicao[2]) ** 2) <= RaioAtr[pos0]:
            if velocidade_nave > 10.0:
                colisao = False
            elif velocidade_nave <= 10.0:
                mineracao(pos0,'asteroide')
            break
    return colisao
# função para colisão
def colisao(pos_player, pos_astro, raio):
    retr = True
    if (math.sqrt((pos_astro[0] -pos_player[0]) ** 2 + (pos_astro[1] -pos_player[1]) ** 2 + (
            pos_astro[2] -pos_player[2]) ** 2)) < raio+10:
        retr = False
    return retr


# colisão para vários astros
def colisaoM(pos_player, pos_atros, raios,comercio_ativ=False):
    global velocidade_nave,mov,camera_posicao
    pros = True

    for pos0, c in enumerate(pos_atros):
        pros = colisao(pos_player, c, raios[pos0])
        if comercio_ativ == True:
            if pros == False and velocidade_nave > 10.0:
                break
            elif pros == False and velocidade_nave <= 10.0:
                # retira a nave de perto
                vetor_saida = lvn.divide_vetores(lvn.subtrai_vetores(c,pos_player),[2,2,2])
                camera_posicao = lvn.subtrai_vetores(pos_player,vetor_saida)
                # comércio
                comercio(pos0)
                mov = False
                pros=True
        else:
            if pros == False:
                break
    return pros


# função para entrada de teclado
def key_callback(window, key, scancode, action, mods):
    global camera_posicao, camera_frente, camera_cima, yaw, pitch, mov,propulsor,velocidade_nave, max_velocidade,angulo_z,combustivel
    '''elif key == glfw.KEY_A:
        camera_posicao -= normaliza_glm_converte_pyrr(pyrr.vector3.cross(camera_frente, camera_cima)) * velocidade_nave
    elif key == glfw.KEY_D:
        camera_posicao += normaliza_glm_converte_pyrr(pyrr.vector3.cross(camera_frente, camera_cima)) * velocidade_nave'''
    # liga propulsor para frente
    if key == glfw.KEY_O:
        mov = True
        propulsor = 1
        # camera_posicao += velocidade_nave * camera_frente
    # liga qualquer propulsor em ação
    elif key == glfw.KEY_P:
        mov = False
        # camera_posicao -= velocidade_nave * camera_frente
    # liga propulsor para trás
    elif key == glfw.KEY_I:
        mov = True
        propulsor = -1
    # gira a camera para cima
    elif key == glfw.KEY_W:
        pitch += 1.75
    # gira a camera para baixo
    elif key == glfw.KEY_S:
        pitch -= 1.75
    # gira a camera para esquerda
    elif key == glfw.KEY_A:
        yaw -= 1.75
    # gira a camera para direita
    elif key == glfw.KEY_D:
        yaw += 1.75
    # aumenta velocidade
    elif key == glfw.KEY_R and action == 1:
        if round(velocidade_nave,2) < max_velocidade:
            velocidade_nave += 10.0
        os.system('cls')
        interface_terminal_nave()
    # diminui velocidade
    elif key == glfw.KEY_T and action == 1:
        if round(velocidade_nave,2) > 0.00:
            velocidade_nave -= 10.00
        os.system('cls')
        interface_terminal_nave()
    # rotaciona no eixo z a camera
    elif key == glfw.KEY_Z:
        angulo_z += 1.75
    # rotaciona no eixo z a camera
    elif key == glfw.KEY_X:
        angulo_z -= 1.75
    # abre interface para visualizar produtos carregados
    elif key == glfw.KEY_2:
        os.system('cls')
        interface_terminal_produtos()
    # volta para interface principal
    elif key == glfw.KEY_1:
        os.system('cls')
        interface_terminal_nave()
    # abre interface para visualização do sistema
    elif key == glfw.KEY_3:
        os.system('cls')
        # loop para renderização
        carrega_planetas_visualizador(posP, posE[0])
        desenha_visualizador()
    # abre interface para teletransporte entre sistemas planetários
    elif key == glfw.KEY_4 and action == 1:
        visualiza_clusteriana()
    # pulo espacial
    elif key == glfw.KEY_H and action == 1:
        if combustivel >= 45:
            time.sleep(1)
            print('\033[31m1\033[m', end='  ')
            time.sleep(1)
            print('\033[32m2\033[m', end='  ')
            time.sleep(1)
            print('\033[35m3\033[m', end='  ')
            time.sleep(1)
            print('\033[36m4\033[m', end='  ')
            time.sleep(1)
            print('\033[37m5\033[m')
            print('\033[33mPULO ESPACIAL\033[m')
            time.sleep(2)
            os.system('cls')
            interface_terminal_nave()
            camera_posicao +=64000 * camera_frente
            combustivel -= 25
    # configurações
    elif key == glfw.KEY_ESCAPE and action == 1:
        configuracoes()
        interface_terminal_nave()
# salva jogo
def carrega_json():
    dados_json = {}
    with open('jogos.json','r') as arquivo:
        dados_json = json.load(arquivo)
    return dados_json
def descarrega_json(dados_json):
    with open('jogos.json','w') as arquivo:
        json.dump(dados_json,arquivo)
# funções principais
def salva_jogo():
    global camera_posicao,camera_cima,velocidade_nave,max_velocidade,peso_nave,pitch,yaw,mov,propulsor,quadrante_atual,dinheiro_banco,instancia_principal,nome_sistema_planetario,combustivel,combustivel_maximo
    global creditos,colisao_atmosfera,produtos_quantidade,carga_atual,carga_maxima,jogo_ativo
    dados_json = carrega_json()
    if len(dados_json) > 0 and dados_json['jogo']['JogoAtivo'] == True:
        return
    #
    dados_json = {}
    # estrutura
    dados_json[f'jogo'] = {
        "CameraPos": [camera_posicao[0], camera_posicao[1], camera_posicao[2]],
        "Velocidade": velocidade_nave,
        "VelocidadeMax": max_velocidade,
        "PesoNave": peso_nave,
        "Pitch": pitch,
        "Yaw": yaw,
        "Mov": mov,
        "Propulsor": propulsor,
        "QuadranteAtual": quadrante_atual,
        "DinheiroBanco": dinheiro_banco,
        "NomeSistemaPlanetario": nome_sistema_planetario,
        "Combustivel": combustivel,
        "CombustivelMaximo": combustivel_maximo,
        "Creditos": creditos,
        "ColisaoAtmosfera": colisao_atmosfera,
        "ProdutosQuantidade": produtos_quantidade,
        "CargaAtual": carga_atual,
        "CargaMaxima": carga_maxima,
        "JogoAtivo": jogo_ativo,
    }
    descarrega_json(dados_json)
def carrega_jogo():
    global camera_posicao, camera_cima, velocidade_nave, max_velocidade, peso_nave, pitch, yaw, mov, propulsor, quadrante_atual, dinheiro_banco, instancia_principal, nome_sistema_planetario, combustivel, combustivel_maximo
    global creditos, colisao_atmosfera, produtos_quantidade, carga_atual, carga_maxima,jogo_ativo
    dados_json = carrega_json()
    # carrega dados
    if dados_json['jogo']['JogoAtivo'] == True:
        camera_posicao = dados_json['jogo']['CameraPos']
        velocidade_nave = dados_json['jogo']['Velocidade']
        max_velocidade = dados_json['jogo']['VelocidadeMax']
        peso_nave = dados_json['jogo']['PesoNave']
        pitch = dados_json['jogo']['Pitch']
        yaw = dados_json['jogo']['Yaw']
        mov = dados_json['jogo']['Mov']
        propulsor = dados_json['jogo']['Propulsor']
        quadrante_atual = dados_json['jogo']['QuadranteAtual']
        dinheiro_banco = dados_json['jogo']['DinheiroBanco']
        nome_sistema_planetario = dados_json['jogo']['NomeSistemaPlanetario']
        combustivel = dados_json['jogo']['Combustivel']
        combustivel_maximo = dados_json['jogo']['CombustivelMaximo']
        creditos = dados_json['jogo']['Creditos']
        colisao_atmosfera = dados_json['jogo']['ColisaoAtmosfera']
        produtos_quantidade = dados_json['jogo']['ProdutosQuantidade']
        carga_atual = dados_json['jogo']['CargaAtual']
        carga_maxima = dados_json['jogo']['CargaMaxima']
        jogo_ativo = dados_json['jogo']['JogoAtivo']

# configurações
def configuracoes():
    global campo_visao
    os.system('cls')
    print('\033[34;1;47m        CONFIGURAÇÕES        \033[m')
    print('\033[0;1;33m1) para alterar no FOV\033[m')
    escolha = int(input('Deseja alterar o que?(999 para passar): '))
    if escolha != 999:
        if escolha == 1:
            print(f'\033[0;1;33mCampo visão:{campo_visao}\033[m')
            quantidade_nova = int(input('Qual o novo campo de visão: '))
            campo_visao = quantidade_nova
    print('\033[33;1;42m         SALVAR JOGO        \033[m')
    salva = str(input('Deseja salvar o jogo?: ')).upper()
    if salva == 'S':
        salva_jogo()
        print('\033[0;1;43mSALVANDO JOGO ATUAL\033[m')
    #
    carrega = str(input('Deseja carregar o jogo anterior?: ')).upper()
    if carrega == 'S':
        carrega_jogo()
        print('\033[0;1;43mCARREGANDO JOGO ANTERIOR\033[m')
    #
    time.sleep(6)
    os.system('cls')
# função para interface de produtos
def interface_terminal_produtos():
    global produtos_quantidade
    print('\033[33;1;42m           Produtos              \033[m')
    for produto in produtos_quantidade.items():
        print(f'\033[35;1;43m  {produto[0]} {produto[1]}t  \033[m')
# função inicial
def init(vertices,faces):
    global vao_id, shader_program_id,id_uniform_projecao, camera_visao, id_uniform_cor_luz, id_uniform_pos_luz,id_uniform_quadro
    glClearColor(0,0,0.2,0)

    # ativa back face culling e z-buffer
    glEnable(GL_DEPTH_TEST)
    # resolve problema da atmosfera
    glDisable(GL_CULL_FACE)
    glDepthFunc(GL_LEQUAL)
    #
    glEnable(GL_CULL_FACE)
    glCullFace(GL_FRONT)
    # ativa transparência
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    # para bordas(muito útil)
    #glBlendFunc(GL_ONE_MINUS_DST_ALPHA,GL_DST_ALPHA)

    # transforma em uma lista de bytes
    vertices = np.array(vertices, np.dtype(np.float32))
    # VAO
    vao_id = glGenVertexArrays(1)  # quantidade de vaos
    # tornar o vao ativo
    glBindVertexArray(vao_id)
    # VBO
    # criar o vbo
    vbo_id = glGenBuffers(1)  # quantidade de vbos
    # tornar o vbo ativo
    glBindBuffer(GL_ARRAY_BUFFER, vbo_id)
    # enviar dados para vbo
    glBufferData(GL_ARRAY_BUFFER,  # tipo de buffer
                 vertices.nbytes,  # quantidade de bytes do buffer
                 vertices,  # dados
                 GL_STATIC_DRAW)  # o uso do buffer
    # descreve os vértices
    glVertexAttribPointer(0,  # código do atributo (posição)
                          3,  # quantidade de valores do atributo
                          GL_FLOAT,  # tipo dos valores do atributo
                          GL_FALSE,  # se deve ser normalizada a cor
                          15 * 4,  # tamanho do pulo para os próximos valores do atributo
                          ctypes.c_void_p(0))  # começo dos valores
    # descreve os vértices
    glVertexAttribPointer(1,  # código do atributo (cor)
                          3,  # quantidade de valores do atributo
                          GL_FLOAT,  # tipo dos valores do atributo
                          GL_FALSE,  # se deve ser normalizada a cor
                          15 * 4,  # tamanh o do pulo para os próximos valores do atributo
                          ctypes.c_void_p(3 * 4))  # começo dos valores
    # descreve os vértices
    glVertexAttribPointer(2,  # código do atributo (normal)
                          3,  # quantidade de valores do atributo
                          GL_FLOAT,  # tipo dos valores do atributo
                          GL_FALSE,  # se deve ser normalizada a cor
                          15 * 4,  # tamanho do pulo para os próximos valores do atributo
                          ctypes.c_void_p(6 * 4))  # começo dos valores
    # descreve os vértices
    glVertexAttribPointer(3,  # código do atributo (translação)
                          3,  # quantidade de valores do atributo
                          GL_FLOAT,  # tipo dos valores do atributo
                          GL_FALSE,  # se deve ser normalizada a cor
                          15 * 4,  # tamanho do pulo para os próximos valores do atributo
                          ctypes.c_void_p(9 * 4))  # começo dos valores
    # descreve os vértices
    glVertexAttribPointer(4,  # código do atributo (tipo de astro)
                          3,  # quantidade de valores do atributo
                          GL_FLOAT,  # tipo do valor do atributo
                          GL_FALSE,  # se deve ser normalizada a cor
                          15 * 4,  # tamanho do pulo para os próximos valores do atributo
                          ctypes.c_void_p(12 * 4)  # começo dos valores
                          )
    glEnableVertexAttribArray(0)  # habilita o atributo de posição location (0)
    glEnableVertexAttribArray(1)  # habilita o atributo de cor location (1)
    glEnableVertexAttribArray(2)  # habilita o atributo de normal location (2)
    glEnableVertexAttribArray(3)  # habilita o atributo de translação location (3)
    glEnableVertexAttribArray(4)  # habilite o atributo de tipo do astro location (4)
    # EBO
    faces = np.array(faces, dtype=np.uint32)
    # cria ebo
    ebo_id = glGenBuffers(1)
    # ativa o ebo
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, ebo_id)
    # enviar dados para o ebo
    glBufferData(GL_ELEMENT_ARRAY_BUFFER,  # tipo do buffer
                 faces.nbytes,  # quantidade de bytes do buffer
                 faces,  # dados
                 GL_STATIC_DRAW)  # o uso do buffer

    # desativa o vbo
    glBindBuffer(GL_ARRAY_BUFFER, 0)
    # desativa vao
    glBindVertexArray(0)
    # desativa ebo
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0)
    # SHADERS

    # criar shaders

    # código-fonte
    #  1-declara a versão de glsl
    #  2-declaração de entrada e saída
    #  3-criação do loop principal
    # detalhes
    #  out - saída
    #  in - entrada
    #  o fragment shader não recebe os atributos diretamente, apenas pelo vertex shader
    shader_fragmento = '''

    #version 430 core 

    // recebimento e inserimento de valores
    // cria a variável de saída da cor
    out vec4 cor_fragmento;
    // recebe a cor do fragmento
    in vec3 fragmento_cor;

    //  recebe o valor da cor da luz
    in vec3 v_cor_luz;
    //  recebe a normal do fragmento
    in vec3 fragmento_normal;
    //  adquire origem da luz
    in vec3 luz_pos;
    //  recebe a posição do fragmento
    in vec3 fragmento_pos;
    //  recebe o tipo do astro
    in vec3 tipo_astro;

    // função inicial
    void main(){
        // comandos e declarações da função inicial
        if (tipo_astro.x == 7) {
            cor_fragmento = vec4(fragmento_cor,.30);
        }
        if (tipo_astro.x == 6) {
            // CÁLCULOS DE ILUMINAÇÃO

            // difusa, peguei de um repositório do github
            vec3 normal = normalize(fragmento_normal);
            vec3 direcao_luz = normalize(luz_pos-fragmento_pos);
            float diff = max(dot(normal, direcao_luz), 0.0);
            vec3 difusa = diff * vec3(1.0f, 1.0f, 1.0f);
        
            cor_fragmento = vec4((fragmento_cor*difusa*1.5)/3,1.);
        }
        if (tipo_astro.x == 5) {
            // CÁLCULOS DE ILUMINAÇÃO

            // difusa, peguei de um repositório do github
            vec3 normal = normalize(fragmento_normal);
            vec3 direcao_luz = normalize(luz_pos-fragmento_pos);
            float diff = max(dot(normal, direcao_luz), 0.0);
            vec3 difusa = diff * vec3(1.0f, 1.0f, 1.0f);
        
            cor_fragmento = vec4(fragmento_cor+difusa,.1);
        }
        if (tipo_astro.x == 4) {
            cor_fragmento = vec4(fragmento_cor+vec3(.20,0,0),.20);
        }
        if (tipo_astro.x == 3) {
            cor_fragmento = vec4(fragmento_cor,1.);
        }
        if (tipo_astro.x == 2 || tipo_astro.x == 1) {
            // CÁLCULOS DE ILUMINAÇÃO

            // difusa, peguei de um repositório do github
            vec3 normal = normalize(fragmento_normal);
            vec3 direcao_luz = normalize(luz_pos-fragmento_pos);
            float diff = max(dot(normal, direcao_luz), 0.0);
            vec3 difusa = diff * vec3(1.0f, 1.0f, 1.0f);

            cor_fragmento = vec4((fragmento_cor/2)*difusa,1.0);
        }
    }        
    '''

    shader_vertices = '''

    #version 430 core

    // carrega o atributo de posição
    layout(location = 0) in vec3 atributo_pos;
    // carrega o atributo de cor     
    layout(location = 1) in vec3 atributo_cor; 
    // carrega o atributo de normal
    layout(location = 2) in vec3 atributo_normal;   
    // carrega o atributo de translação
    layout(location = 3) in vec3 atributo_trans; 
    // carrega o atributo de tipo do astro
    layout(location = 4) in vec3 astro_tipo;

    out vec3 fragmento_cor;
    // matriz de projeção
    uniform mat4 matriz;
    // cor da luz
    uniform vec3 cor_luz;
    // posição da luz
    uniform vec3 pos_luz;
    // quadro
    uniform int quadro;
    out vec3 v_cor_luz;
    // normal do vértice
    out vec3 fragmento_normal;
    // direciona a posição do pixel
    out vec3 fragmento_pos;
    // saida para a posição da luz
    out vec3 luz_pos;
    // saída para o tipo de astro
    out vec3 tipo_astro;
    // função inicial
    void main(){
        // comandos e declarações da função inicial
        // informa posição do vértice
        if (astro_tipo.x == 7) {
            vec3 atributo_trans2 = (atributo_trans+vec3(2,0.,0.)*quadro);
            gl_Position = matriz*vec4((atributo_pos+atributo_trans2),1.0);
        }else {
            gl_Position = matriz*vec4((atributo_pos+atributo_trans),1.0);
        }
        // inseri valor ao vetor de saída para cor
        fragmento_cor = vec3(atributo_cor);
        // inseri valor ao vetor de saída para a cor da luz
        v_cor_luz = vec3(cor_luz);
        // inseri valor ao vetor de saída para o vetor normal
        fragmento_normal = vec3(atributo_normal);
        // inseri valor ao vetor de saída para a posição do fragmento
        fragmento_pos = vec3(atributo_pos)+vec3(atributo_trans);
        // inseri valor ao vetor de saída para a posição da luz
        luz_pos = vec3(pos_luz);
        // inseri valor ao vetor de saída
        tipo_astro = vec3(astro_tipo);
    }               
    '''

    # criar objeto vertex shader
    vertex_id = glCreateShader(GL_VERTEX_SHADER)  # id do shader
    # enviar o código-fonte do shader
    glShaderSource(vertex_id, shader_vertices)  # utiliza o id para enviar o shader
    # compilar o vertex shader
    glCompileShader(vertex_id)  # compila o código-fonte do shader
    # vereficar se existe um erro
    if not glGetShaderiv(vertex_id, GL_COMPILE_STATUS):
        # se houver erro o imprime na tela
        info = glGetShaderInfoLog(vertex_id)
        print(info)

    # criar objeto fragment shader
    fragment_id = glCreateShader(GL_FRAGMENT_SHADER)  # id do shader
    # enviar o código-fonte do shader
    glShaderSource(fragment_id, shader_fragmento)  # utiliza o id para enviar o shader
    # compilar o fragment shader
    glCompileShader(fragment_id)  # compila o código-fonte do shader
    # vereficar se existe um erro
    if not glGetShaderiv(fragment_id, GL_COMPILE_STATUS):
        # se houver erro o imprime na tela
        info = glGetShaderInfoLog(fragment_id)
        print(info)

    # unir os shader
    # criar shader program
    shader_program_id = glCreateProgram()
    # associa shaders
    glAttachShader(shader_program_id, vertex_id)
    glAttachShader(shader_program_id, fragment_id)
    # 'linka' os shader
    glLinkProgram(shader_program_id)
    # descobre a localização do uniform dentro de um shader
    id_uniform_projecao = glGetUniformLocation(shader_program_id, 'matriz')
    id_uniform_cor_luz = glGetUniformLocation(shader_program_id, 'cor_luz')
    id_uniform_pos_luz = glGetUniformLocation(shader_program_id, 'pos_luz')
    id_uniform_quadro = glGetUniformLocation(shader_program_id, 'quadro')
    # trata matrix de visão
    camera_visao = pyrr.matrix44.create_from_translation(pyrr.Vector3([0.0, 0.0, -3.0]))


# função para desenho
def render(pos_luz,quantidade_faces,quantidade_vertices):
    global vao_id, shader_program_id, camera_visao, id_uniform_cor_luz, angulo_y, angulo_x, camera_posicao,camera_cima,angulo_z,campo_visao,quadro
    # limpa a tela utilizando junto, o z-buffer
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # ATIVA
    # ativa os shader
    glUseProgram(shader_program_id)
    ########
    # cálculo matricial para renderização 3D

    direcao = pyrr.Vector3([0.0, 0.0, 0.0])
    direcao[0] = math.cos(math.radians(yaw)) * math.cos(math.radians(pitch))
    direcao[1] = math.sin(math.radians(pitch))
    direcao[2] = math.sin(math.radians(yaw)) * math.cos(math.radians(pitch))

    camera_frente = normaliza_glm_converte_pyrr(direcao)

    matriz_LookAt = pyrr.matrix44.create_look_at(eye=camera_posicao, target=camera_posicao + camera_frente,
                                                 up=camera_cima)

    aspect_ratio = 600 / 600
    # matrizes
    projecao = pyrr.matrix44.create_perspective_projection_matrix(campo_visao, aspect_ratio, 1, 80000000.0)
    model_y = pyrr.matrix44.create_from_x_rotation(math.radians(angulo_x))
    model_x = pyrr.matrix44.create_from_y_rotation(math.radians(angulo_y))
    model_z = pyrr.matrix44.create_from_z_rotation(math.radians(angulo_z))

    # multiplição de matrizes
    matrix_completa_projecao = pyrr.matrix44.multiply(model_z, matriz_LookAt)
    matrix_completa_projecao = pyrr.matrix44.multiply(model_y, matrix_completa_projecao)
    matrix_completa_projecao = pyrr.matrix44.multiply(model_x, matrix_completa_projecao)
    matrix_completa_projecao = pyrr.matrix44.multiply(matrix_completa_projecao, projecao)

    ########
    # deixa o vao ativo
    glBindVertexArray(vao_id)
    # desenha
    # dar valor aos uniforms
    # manda informação para o uniform
    glUniformMatrix4fv(id_uniform_projecao,  # local do uniform
                       1,  # quantidade de valores a serem inseridos
                       GL_FALSE,  # se deve haver transposição
                       matrix_completa_projecao  # dado a ser inserido no uniform
                       )
    glUniform3f(id_uniform_cor_luz, 1.0, 1.0, 1.0)
    glUniform3f(id_uniform_pos_luz, pos_luz[0], pos_luz[1], pos_luz[2])
    glUniform1i(id_uniform_quadro, quadro)

    # desenho indexado
    glDrawElements(GL_TRIANGLES,  # modo de desenho
                   3 * quantidade_faces,  # onde deve terminar
                   GL_UNSIGNED_INT,  # tipo de dados nos índices
                   None  # onde deve começar
                   )

    # desenho não indexado
    # glDrawArrays(GL_TRIANGLES,# modo de desenho
    #              0,# onde deve começar
    #              quantidade_vertices# onde deve terminer
    #              )

    # DESATIVA
    # desativa o vao
    glBindVertexArray(0)
    # desativa shaders
    glUseProgram(0)
# função para gerar o dados
def gera_dados(pos_estrela):
    global instancia_principal,raiosAT
    informacoes = cria_sistema(pos_estrela,instancia_principal)
    # informações dos planetas
    raiosP = informacoes['planetas'][1]
    posP = informacoes['planetas'][0]
    corP = informacoes['planetas'][2]
    corRaioP = informacoes['planetas'][4]
    ativ = informacoes['planetas'][3]
    angAnel = informacoes['planetas'][5]
    nomeP = informacoes['planetas'][6]
    especieP = informacoes['planetas'][7]
    populacaoP = informacoes['planetas'][8]
    # informações para satélites naturais
    raiosSN = informacoes['satelites'][1]
    posSN = informacoes['satelites'][0]
    corSN = informacoes['satelites'][2]
    # informações para estrelas
    raiosE = informacoes['estrela'][1]
    posE = informacoes['estrela'][0]
    corE = informacoes['estrela'][2]
    nomeE = informacoes['estrela'][3]
    pos_luz = pyrr.Vector3(informacoes['estrela'][0])

    # adquire os dados dos triângulos
    planetas_dados = cria_esfera(raiosP, posP, len(posP), corRaioP, corP, ativ, 0, lvn.preenche_vetor(1, 3), angAnel,True)
    satelites_dados = cria_esfera(raiosSN, posSN, len(posSN), [[], [], []], corSN,
                                  lvn.preenche_vetor(False, len(posSN)),
                                  len(planetas_dados[0]), lvn.preenche_vetor(2, 3), angAnel)
    estrelas_dados = cria_esfera(raiosE, posE, len(posE), [], corE, lvn.preenche_vetor(False, 1),
                                 len(planetas_dados[0] + satelites_dados[0]), lvn.preenche_vetor(3, 3), angAnel)
    estrelas_dados_brilho = cria_esfera([raiosE[0]+1500],posE,len(posE),[],corE,lvn.preenche_vetor(False,1),len(planetas_dados[0]+satelites_dados[0]+
                                       estrelas_dados[0]),lvn.preenche_vetor(4,3),angAnel)
    for c in raiosP:
        raiosAt.append(c+1000)
    # astmosfera
    planetas_atmosfera = cria_esfera(
        raiosAt,
        posP,len(posP),[],lvn.preenche_vetor([.6,0,1],len(posP)),lvn.preenche_vetor(False,len(posP)),len(planetas_dados[0]+satelites_dados[0]+estrelas_dados[0]+
        estrelas_dados_brilho[0]),lvn.preenche_vetor(5,3),angAnel
    )
    # asteroides
    asteroides_dados = gera_posicao_asteroides(pos_estrela, len(planetas_dados[0]+satelites_dados[0]+estrelas_dados[0]+estrelas_dados_brilho[0]+planetas_atmosfera[0]))
    # nuvens de poeira cósmica
    poeira_dados = gera_dados_poeira_cosmica(pos_estrela, len(planetas_dados[0]+satelites_dados[0]+estrelas_dados[0]+estrelas_dados_brilho[0]+planetas_atmosfera[0]+asteroides_dados[0]))
    #
    dados = [planetas_dados[0] + satelites_dados[0] + estrelas_dados[0] + estrelas_dados_brilho[0]+planetas_atmosfera[0]+asteroides_dados[0]+poeira_dados[0],
             planetas_dados[1] + satelites_dados[1] + estrelas_dados[1] + estrelas_dados_brilho[1]+planetas_atmosfera[1]+asteroides_dados[1]+poeira_dados[1]]
    vertices = dados[0]
    faces = dados[1]

    # quantidade de vértices
    quantidade_vertices = len(vertices)
    # quantidade de faces
    quantidade_faces = len(faces)
    return [vertices,faces,quantidade_vertices,quantidade_faces,posP,raiosP,nomeP,posE, raiosE,posSN,raiosSN,nomeE,especieP,populacaoP]
# função para interface de terminal da nave
def interface_terminal_nave():
    global velocidade_nave,combustivel,carga_atual,carga_maxima,creditos,produtos_quantidade,colisao_atmosfera
    print('\033[35;1;44m--- CONSOLE DA NAVE ---\033[m')
    print(f'    \033[32;1;43mvelocidade:{abs(velocidade_nave):.2f}\033[m')
    print(f'   \033[34;1;45mcombustivel:{combustivel:.1f}\033[m')
    print(f'    \033[33;1;42mcréditos: {creditos}\033[m')
    print(f'      \033[36;1;47mcarga: {carga_atual}/{carga_maxima}\033[m')
    print(colisao_atmosfera)
# função para plotar os planetas no visualizador
def carrega_planetas_visualizador(posp,pose):
    global visualizador_espacial,medida_chunk
    for c in posp:
        pos_projetada = lvn.divide_vetores(lvn.subtrai_vetores(pose,[c[0],c[1],c[2]]),[medida_chunk,medida_chunk,medida_chunk])
        pos_projetada = [pos_projetada[0]-int(pos_projetada[0]),pos_projetada[1]-int(pos_projetada[1]),pos_projetada[2]-int(pos_projetada[2])]
        pos_projetada = lvn.multiplica_vetores(pos_projetada,[10,10,10])
        pos_projetada = [int(pos_projetada[0]),int(pos_projetada[1]),int(pos_projetada[2])]
        if pos_projetada[0] < 10 and pos_projetada[2] < 10:
            visualizador_espacial[pos_projetada[0]][pos_projetada[2]] = '\033[0;1;42mO\033[m'
    # estrela
    visualizador_espacial[5][5] = '\033[0;1;43m*\033[m'
# desenha visualizador
def desenha_visualizador():
    global visualizador_espacial, nome_sistema_planetario,nomeE
    print('\033[0;1;45mVISUALIZAÇÃO DO SISTEMA\033[m')
    print(f'\033[0;1;44m{" "*(11-len(nome_sistema_planetario)+2)}{nome_sistema_planetario.upper()}{" "*(11-len(nome_sistema_planetario)+4)}\033[m')
    print(f'\033[0;1;43mNome da estrela: {nomeE}\033[m')
    print('||'*10)
    for c in visualizador_espacial:
        for v in c:
            print(f'\033[0;1;42m{v}\033[m',end='\033[0;1;42m \033[m')
        print('||')
# função central
def main():
    global mov, camera_posicao,propulsor,combustivel,quadrante_atual,medida_chunk,vertices, faces, quantidade_vertices, quantidade_faces, posP, raiosP, posE, raiosE \
        , posSN, raiosSN,nomeP,carga_atual, nome_sistema_planetario,nomeE,especieP,populacaoP,instancia_principal,raiosAt,colisao_atmosfera,posAtr,RaioAtr,nomeAtr,materialAtr\
        ,posNuvemPoeira,raiosNuvemPoeira,corNuvemPoeira,jogo_ativo,quadro

    # atributos
    # pos,cor,normal,translação(vetor),tipo do vértice

    pos_estrela = lvn.soma_vetores([0, 0, 0],
                                   lvn.multiplica_vetores(quadrante_atual, [medida_chunk, medida_chunk, medida_chunk]))

    vertices, faces, quantidade_vertices, quantidade_faces, posP, raiosP,nomeP, posE, raiosE, posSN, raiosSN ,nomeE,especieP,populacaoP = gera_dados(pos_estrela)
    # cria janela
    glfw.init()
    window = glfw.create_window(600, 600, "Children Of The Stars", None, None)
    # faz entrada de teclado
    glfw.set_key_callback(window, key_callback)
    # utiliza o contexto opengl
    glfw.make_context_current(window)
    # limita o fps
    glfw.swap_interval(1)
    # utiliza a função inicial
    init(vertices,faces)

    os.system('cls')

    interface_terminal_nave()
    # música
    toca_musica_fundo()
    while not glfw.window_should_close(window):
        quadro += 1
        # renderiza
        render(pos_estrela,quantidade_faces,quantidade_vertices)
        gravidade(posP, raiosP)
        gravidade(posE, raiosE)
        gravidade(posSN,raiosSN)
        # trata a carga
        carga_atual = produtos_quantidade["comida"]+ produtos_quantidade["minérios"]+produtos_quantidade['têxteis']+produtos_quantidade['artigos médicos']+produtos_quantidade['armas']+produtos_quantidade['computadores']+produtos_quantidade['robôs']+produtos_quantidade['DNA animal modificado']
        # colisões
        if colisaoM(camera_posicao, posP, raiosP,True) == False:
            jogo_ativo = False
            break
        if colisaoM(camera_posicao,posSN,raiosSN) == False:
            jogo_ativo = False
            break
        if colisaoM(camera_posicao, posE, raiosE) == False:
            jogo_ativo = False
            break
        if colisao_asteroides() == False:
            jogo_ativo = False
            break
        if colisaoM(camera_posicao, posP,raiosAt) == False and colisao_atmosfera == '':
            colisao_atmosfera = '\033[0;1;41mADENTRANDO ATMOSFERA\033[m'
            os.system('cls')
            interface_terminal_nave()
        if colisaoM(camera_posicao,posP,raiosAt) == True and colisao_atmosfera == '\033[0;1;41mADENTRANDO ATMOSFERA\033[m':
            colisao_atmosfera = ''
            os.system('cls')
            interface_terminal_nave()

        # movimentação
        if mov == True and combustivel > 0:
            if propulsor == 1:
                camera_posicao += (velocidade_nave / 6) * camera_frente
                if velocidade_nave != 0:
                    combustivel = max(combustivel - 0.00005,0)
            else:
                camera_posicao -= (velocidade_nave / 6) * camera_frente
                if velocidade_nave != 0:
                    combustivel = max(combustivel - 0.00005,0)
        # if colisaoM([camera_posicao.x, camera_posicao.y, camera_posicao.z],posSN,raiosSN,[1.,1.,1]) == False:
        #     break
        # configurações
        glfw.poll_events()
        glfw.swap_buffers(window)
        # carrega localização no chunk
        # trata quadrante
        quadrante_novo = camera_posicao / pyrr.Vector3([medida_chunk, medida_chunk, medida_chunk])
        quadrante_novo = [int(round(quadrante_novo[0])),int(round(quadrante_novo[1])),int(round(quadrante_novo[2]))]
        if quadrante_novo != [int(quadrante_atual[0]),int(quadrante_atual[1]),int(quadrante_atual[2])]:
            pos_estrela = lvn.soma_vetores([0, 0, 0],lvn.multiplica_vetores(quadrante_novo,[medida_chunk, medida_chunk, medida_chunk]))
            quadrante_atual = quadrante_novo[:]
            vertices= faces= quantidade_vertices= quantidade_faces= posP= raiosP= posE= raiosE= posSN= raiosSN= nomeP = especieP =populacaoP= []
            # asteroides
            posAtr = []
            RaioAtr = []
            nomeAtr = []
            materialAtr = []
            # nuvens de poeira cósmica
            posNuvemPoeira = []
            raiosNuvemPoeira = []
            corNuvemPoeira = []
            #
            instancia_principal = random.Random(int(quadrante_atual[0]) + int(quadrante_atual[1]) + int(quadrante_atual[2]))
            nome_sistema_planetario = gera_nome(instancia_principal)
            # utiliza a função inicial
            vertices, faces, quantidade_vertices, quantidade_faces, posP, raiosP, nomeP, posE, raiosE, posSN, raiosSN, nomeE, especieP, populacaoP = gera_dados(
                pos_estrela)
            init(vertices, faces)
    #
    if jogo_ativo == False:
        salva_jogo()
    # termina janela
    glfw.terminate()


# utiliza função central
main()