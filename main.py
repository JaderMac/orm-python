from database import db, Usuario, Anuncio

db.connect()

db.create_tables([Usuario, Anuncio])

# usuario = Usuario.create(nome="Jader Machado", email="jader@univesp.pi", senha="112233")

# print("Novo Usuario", usuario.id, usuario.nome, usuario.email)

# Criando usuarios
# Usuario.create(nome="Jader Teste", email="jader0@univesp.pi", senha="112233")
# Usuario.create(nome="Jader Teste 1", email="jader1@univesp.pi", senha="112233")
# Usuario.create(nome="Jader Teste 2", email="jader2@univesp.pi", senha="112233")
# Usuario.create(nome="Jader Teste 3", email="jader3@univesp.pi", senha="112233")

# Buscando usuario pelo ID
usuario1  = Usuario.get(Usuario.id == 3)
print(usuario1.nome)

# Buscando usuario pelo email
usuario2  = Usuario.get(Usuario.email == "jader@univesp.pi")
print(usuario2.nome)

# Atualizando usuario
usuario3  = Usuario.get(Usuario.email == "jader3@univesp.pi")
usuario3.nome = "Analista de Testes 1"
usuario3.save
print(usuario3.nome)

print("Email duplicado")
try: 
    usuario_emailDuplicado = Usuario.create(nome="Jader Teste", email="jader0@univesp.pi", senha="112233")
except:
    print("Email existente!")

# Deletando o primeiro usuario1
# usuario_deletado = Usuario.get(Usuario.id == 4)
# usuario_deletado.delete_instance()
# try:
#     Usuario.get(Usuario.id == 4)
# except:
#     print("Usuario deletado")


# Criando Anuncio que recebe usuario como chave estrangeira
usuario_dono_do_anuncio = Usuario.get(Usuario.nome == "Jader Machado")

anuncio = Anuncio.create(
    usuario = usuario_dono_do_anuncio,
    titulo = "Video de Casamento",
    descricao = "O Projeto de um video de casamento",
    valor = 500.0
)

Anuncio.create(usuario=usuario_dono_do_anuncio, titulo = "anuncio tv", descricao="TVzona TOP", valor=1000.0)
Anuncio.create(usuario=usuario_dono_do_anuncio, titulo = "anuncio tv 1", descricao="TVzona TOP", valor=1300.0)
Anuncio.create(usuario=usuario_dono_do_anuncio, titulo = "anuncio tv 2 ", descricao="TVzona TOP", valor=4000.0)
Anuncio.create(usuario=usuario_dono_do_anuncio, titulo = "anuncio tv 3", descricao="TVzona TOP", valor=1500.0)

print("Anuncios Criados")
anuncios_criados = Anuncio.select().join(Usuario).where(Usuario.nome == "Jader Machado")
for a in anuncios_criados:
    print("-", a.id, a.titulo, a.valor)

# Deleta todos anuncios
Anuncio.delete().execute()

print("qtd de anuncios: ", Anuncio.select().count())