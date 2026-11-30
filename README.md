# Projeto_LinguagemProgramação
Projeto para a disciplina de Linguagem de Programação, 2º período do curso tecnólogo em Sistemas para Internet pelo IF Sertão PE - Campus Salgueiro.
------------------------------------------------------------------------------------------------------------------
**Desenvolvido por: Maria Izabel Vasconcelos Maia**
------------------------------------------------------------------------------------------------------------------
**Nome do projeto: Sistema de gerenciamento de consumo de mídias de entretenimento.**

------------------------------------------------------------------------------------------------------------------

**Descrição do que se trata o projeto e qual o objetivo do sistema desenvolvido:**
O projeto consiste em uma aplicação desktop desenvolvida em Python com a persistência de dados em banco relacional SQLite. O objetivo é permitir que o usuário cadastre, organize e acompanhe seu histórico pessoal de consumo de mídias, independente do formato, aplicando todas as operações de um CRUD.

------------------------------------------------------------------------------------------------------------------

**Qual problema que o sistema busca resolver?:**
A perca de controle de onde o usuário parou/pausou de assistir/consumir a obra, o esquecimento de títulos, e a falta de um local centralizado para armazenar resenhas críticas e opiniões do usuário. O sistema resolve o problema centralizando todo o histórico em um único catálogo local segmentado por estágio de consumo e com registros exatos para acompanhar de onde parou, assim centralizando em um único sistema algo que é utilizado em diversas plataformas direcionadas a apenas um tipo de mídia específica.

------------------------------------------------------------------------------------------------------------------

**Quais tecnologias foram utilizadas?:**
VSCode- Atuando como IDE(Ambiente de Desenvolvimento Integrado) do projeto, onde foi escrito, organizado e executado o projeto;
Python 3- Linguagem principal e obrigatória da disciplina, utilizada para toda a lógica de negócio, validações e interface de linha de comando;
SQLite- Sistema de banco de dados relacional embutido na biblioteca padrão do Python, utilizado para armazenar os registros de uma forma persistente sem necessidade de servidores externos;
Git e Github- Ferramentas utilizadas para controle de versão e hospedagem do projeto.

------------------------------------------------------------------------------------------------------------------

**Quais são as funcionalidades implementadas?:**
Cadastramento de mídias (CREATE): Resgitro de mídias contendo título(obrigatório), formato(obrigatório, exemplo: Filme, livro, série, etc.), ano de lançamento, autor, status de consumo, progresso atual, nota pessoal e resenha opcional.
Consulta organizada por abas de status (READ): Listagem segmentada nas categorias de consumo (Quero consumir, em andamento, concluído, abandonado), além de visualização geral e busca filtrada.
Atualização de progresso e status (UPDATE): Edição de qualquer registro existente pelo ID, peermitir atualização do status de episódio/capítulo atual, mover a obra entre as categorias de status e adicionar ou editar resenhas e notas.
Exclusão segura (DELETE): Remoção permanente de registros a partir do ID, com etapa obrigatória de confirmação antes da exclusão definitiva dos dados.
Validação de entradas: Tratamento de impedir o cadastramento de obras com título em branco, ano digitado de forma incorreta (fora do padrão de 4 dígitos), notas fora deum intervalo entre 0 e 10 e opções inválidas nos menus.

------------------------------------------------------------------------------------------------------------------
**Pré-requisitos para funcionamento do projeto:**
- Possuir Python 3.10 ou versão superior instalada na máquina (Nenhuma bibliotecca externa precisa ser instalada, pois o projeto utiliza apenas módulos nativos da biblioteca padrão do Python (sqlite3 para o banco de dados e tkinter para a interface gráfica).).
- Para usuários Linux: Caso o Tkinter não venha habilitado por padrão na sua distribuição, instale-o via terminal com sudo apt install python3-tk.
  
**Passo-a-passo para executar:**
Clone o repositório para o seu computador (ou baixe e extraia o arquivo .zip pelo GitHub):
  bash
   git clone [https://github.com/maiabel05/Projeto_LinguagemP.git](https://github.com/maiabel05/Projeto_LinguagemP.git/)
   
------------------------------------------------------------------------------------------------------------------

**Sobre o armazenamento de dados:**
Os dados são armazenados localmente em um arquivo de banco de dados relacional chamado **_midia.db_**, gerenciado pelo SQLite.
Na primeira execução do programa, a função _criar_tabela()_ (localizada em _database.py_) verifica se o banco e a tabela _midias_ existem; caso contrário, os cria automaticamente com as seguintes colunas:
- ID (INTEGER PRIMARY KEY AUTOINCREMENT): Identificador único da obra.
- Titulo (TEXT NOT NULL): Título obrigatório da mídia.
- Formato (TEXT NOT NULL): Categoria obrigatória da mídia.
- Ano (INTEGER): Ano de lançamento.
- Autor (TEXT): Autor responsável pela mídia.
- Status (TEXT NOT NULL): Estágio atual de consumo.
- Progresso (TEXT): Marcação livre de onde o usuário parou.
- Nota (REAL): Avaliação numérica de 0.0 a 10.0.
- Resenha (TEXT): Texto livre e opcional para resenha crítica/opinião do usuário.

Todas as operações de inserção, alteração e exclusão executam _conn.conmit()_, garantindo que as informações permaneçam salvas mesmo após o encerramento do programa.

------------------------------------------------------------------------------------------------------------------

**Exemplos de utilização do sistema:**
**CREATE** - Cadastro de uma nova mídia
1. Ao abrir a aplicação, o formulário **Detalhes de Mídia** (painel esquerdo) estará limpo e pronto para um novo registro.
2. Preencha os campos da obra desejada - por exemplo:
   Título: Detective Conan
   Formato: Anime
   Ano: 1996
   Autor: Gosho Aoyama
   Status: Em andamento
   Progresso: Ep. 565
   Nota: 9
   Resenha Crítica: Obra muito bem desenvolvida.
3. Clique no botão **Criar novo**. O sistema validará os dados, salvará no banco SQLite e selecionará automaticamente a aba **Em andamento**.

**READ** - Consulta e busca por título.
**Navegação por abas:** Na parte superior do painel direeito, clique entre as abas **Quero ver**,**Em andamento**, **Concluído** e **Aabandonado** para visualizar apenas as obrass daquele estágio e conferir o contador total de itens ao lado do nome de cada aba.
**Filtro em tempo real:** Digite parte do nome da e uma obra na barra **Buscar por título:**. Todas as abas serão filtradas instantaneamente conforme você digita. Para voltar a exibir tudo, clique em **Limpar busca**.

**UPDATE** - Atualização de progresso, avaliação e mudança de aba
1. Clique sobre qualquer linha da tabela na aba atual.
2. Todos os dados da obra serão carregados automaticamente no formulário à esquerda, habilitando os botões **Atualizar** e **Exluir obra**.
3. Altere o **Status** para o desejado, atualize o progresso para, por exemplo, o episódio qual o usuário assistiu por último, se já concluído, marca como `Concluído, adiciona uma nota como por exemplo: 9.8, e se quiser, escreve uma resenha.
4. Clique em **Atualizar**. O registro sairá da aba **Em andamento** e aparecerá imediatamente em aba **Concluído**.

**DELETE** - Exclusão de registro
1. Selecione a obra desejada da tabela de qualquer aba.
2. Clique no botão **Excluir obra** no canto inferior esquerdo.
3. Na janela de confirmação exibida pelo sistema, clique em **Sim (Yes)** para remover o registro permanentemente do banco de dados e atualizar os contadores das abas.

------------------------------------------------------------------------------------------------------------------
**Mudanças feitas após últimas análises:**
- Adição de aba para filtrar por formato da mídia.
- Status de pausado para as obras.
- Problema em relação a aba "Todos" não apresentar todas as obras cadastradas corrigido.

------------------------------------------------------------------------------------------------------------------
**O que pode melhorar?**
- Suporte para o usuário selecionar uma imagem local (pôster/capa) para representar cada obra.
- Ampliação da lista de formatos de mídia suportados pelo sistema.
- Adição de tags e gêneros para tornar os filtros de pesquisa mais precisos.
- Novos campos para informar a plataforma onde a mídia está disponível e seu país de origem.
  
------------------------------------------------------------------------------------------------------------------

**Tela Inicial:**
![Inicial](https://private-user-images.githubusercontent.com/338642720/722906190-fe45da76-c7f9-4b31-91d7-9ce1e4736d91.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTk0MzUsIm5iZiI6MTc5NTk5OTEzNSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTA2MTkwLWZlNDVkYTc2LWM3ZjktNGIzMS05MWQ3LTljZTFlNDczNmQ5MS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMDM4NTVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT0xNzQ2YjAzN2Y5ZjUwMjNhYmNjMTA2NGE4ZDYwNGM4OTg4MjVkMmUxMjIwMjhiOTg0MmJhYmVjMDllYmM5ZGEzJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.Bm1nkhCQVN330e7ry51MxamE3XnYgw503B35wigyjDk)

**Caixa de seleção aberta com opções para filtrar por formato da mídia:**
![FiltroM](https://private-user-images.githubusercontent.com/338642720/722907468-d2431723-ee84-4ccb-9e07-0454fb689e7d.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTk2NDIsIm5iZiI6MTc5NTk5OTM0MiwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTA3NDY4LWQyNDMxNzIzLWVlODQtNGNjYi05ZTA3LTA0NTRmYjY4OWU3ZC5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMDQyMjJaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT0zZmIxYTE1OTI3MWFiMzU0YmMwN2Y3ODA5Yjc5NTc0MzhmZWVmNDQ1OTZhMWVkYTk4OGI3NjUyNGRmOGFmMDQwJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.hIzDWrJYjEGOQhvmf29hwj_XviKUOAZ7KQSGKQBBIkw)

**Demonstração - Aba** **'Quero ver':**
![QueroVer](https://private-user-images.githubusercontent.com/338642720/722908046-ff4f4007-eaaa-4a50-936f-fda54835d0cd.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTk3MjgsIm5iZiI6MTc5NTk5OTQyOCwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTA4MDQ2LWZmNGY0MDA3LWVhYWEtNGE1MC05MzZmLWZkYTU0ODM1ZDBjZC5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMDQzNDhaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT02MTg4MzM3ZDVlMzJhMTkzNDc0MmJkODI4MzA4YjNhYzg2ZjRjZmFhYjljYzZjYzgzZDA2YTA1ODUzYWQyNTJhJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.8lPmtTOJ3zwPU_V2I05T1aFUVarRSg5hrdsw9nJ3zvo)

**Demonstração -** **Tela quando salvar mídia:**
![Salvo](https://private-user-images.githubusercontent.com/338642720/722908988-6e4adc34-d3ed-4075-8c89-a87febdd0865.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTk4NzgsIm5iZiI6MTc5NTk5OTU3OCwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTA4OTg4LTZlNGFkYzM0LWQzZWQtNDA3NS04Yzg5LWE4N2ZlYmRkMDg2NS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMDQ2MThaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT0zNjI5ZjA0YTZlOGIyZTIxMjBlYzQ2NGNiY2IxMTY3MWYxY2ZjNzhmNjkwY2ZjODdmYWQzZjM2Y2VhYmM0ZTBlJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.FeKL5nO3GXEa1GVavFjuZfOGbIhjWYDJ9z9eep7Gwag)

**Área de Cadastro - Menu para formato de obras:**
![MenuF](https://private-user-images.githubusercontent.com/338642720/722915207-21637627-c157-44fd-b76d-2a038ce98d97.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYwMDA3NDksIm5iZiI6MTc5NjAwMDQ0OSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTE1MjA3LTIxNjM3NjI3LWMxNTctNDRmZC1iNzZkLTJhMDM4Y2U5OGQ5Ny5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMTAwNDlaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT02YjUwOTRjNGRhZWM2NWVlNzczMzM2MGFlMDVlNGRiNTEzNWE0N2JkZDU3ZjJiNWU0OTEzZjJhNzUyMmMzYjg0JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.eRm6RmBZkk00lR_9s_QlB4-3cSReHpbcmrSCZ_FO8Io)

**Área de Cadastro - Menu para status de consumo:**
![MenuS](https://private-user-images.githubusercontent.com/338642720/722915206-3bf9a709-5930-4168-97c3-d19eededc845.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYwMDA3NDksIm5iZiI6MTc5NjAwMDQ0OSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTE1MjA2LTNiZjlhNzA5LTU5MzAtNDE2OC05N2MzLWQxOWVlZGVkYzg0NS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMTAwNDlaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT02NTkzZTA3Y2E0MWZmODg0YmFkNjFiN2YyZjNmMjFiZGYyMDc0ZWI2YzYzNjNlYTZlNDBjZjU0OWVlMDk2NzM2JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.d2uWqgcxelrmGZ8V0inp4pPnILvlqIPL9jZKDNT-YR0)

**Midias.db em funcionamento após cadastramento:**
![midias](https://private-user-images.githubusercontent.com/338642720/722917040-53efadc4-a9c5-494f-a659-78ac6903f337.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYwMDEwMDUsIm5iZiI6MTc5NjAwMDcwNSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyOTE3MDQwLTUzZWZhZGM0LWE5YzUtNDk0Zi1hNjU5LTc4YWM2OTAzZjMzNy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTMwJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEzMFQwMTA1MDVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1jMDlhNzQ0MDE5NjQ3NjhiYmIzMjc5ZWU1ZTNmOTY5YWY3ZmRjOGY4MDk2OGVmYWFlMDM3OTdjODhjODgyM2Q1JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.02WiXhrB3ADu8enSbPe779MmoUKEbGTnpOXO5m-9_PM)
