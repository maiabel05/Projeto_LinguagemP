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

------------------------------------------------------------------------------------------------------------------

**Tela Inicial**
![Inicial](https://private-user-images.githubusercontent.com/338642720/722877042-0048b85e-7107-4528-93ff-02bc52c15e4c.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTQ5NDksIm5iZiI6MTc5NTk5NDY0OSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyODc3MDQyLTAwNDhiODVlLTcxMDctNDUyOC05M2ZmLTAyYmM1MmMxNWU0Yy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTI5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEyOVQyMzI0MDlaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1kZWNkN2U4NGQ3MGRjNDZlMGNmY2ExNDA2OWRmNjljNDY1ZGE2Mzk5OTQ5MDA0MDQyYjk0MWJmYmQ4YThhNjgzJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.mMnXbEw2kGeu8h8uTxamKKLrzWef31l8PIeAxWUeLic)

**Caixa de seleção aberta com opções para filtrar por formato da mídia**
![FiltroM](https://private-user-images.githubusercontent.com/338642720/722874046-07bcf300-cab7-489b-ba19-e19e1c331407.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTUwMDgsIm5iZiI6MTc5NTk5NDcwOCwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyODc0MDQ2LTA3YmNmMzAwLWNhYjctNDg5Yi1iYTE5LWUxOWUxYzMzMTQwNy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTI5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEyOVQyMzI1MDhaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1mZjAzNmE5Y2VkZTQ0MjQyMjY3OTlkNjY0NDlkZmQ3MGM3YTZiMjFhNzcxMDI5NTA2MTQzNWFjMmNiOWEzYzg4JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.7wSiIzVKRYu78Rcngkf877LsMMdFgXAlHUp9_EcxoNg)

**Demonstração: Aba** **Quero ver**
![QueroVer](https://private-user-images.githubusercontent.com/338642720/722879319-0ef224bb-e714-4caf-b961-c9c02b071328.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTUyMTksIm5iZiI6MTc5NTk5NDkxOSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyODc5MzE5LTBlZjIyNGJiLWU3MTQtNGNhZi1iOTYxLWM5YzAyYjA3MTMyOC5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTI5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEyOVQyMzI4MzlaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1kMzY0MjhkMTQzNjUwMjMxMDgzYjQ3ZDI1YzRlZmIwNTc2Yzg5MDgxOGY1ZmIwM2FhZDc1MmUyNjRmNTI4Yzk2JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.fMeWsfj1xFrzcdOQ9d9Q98b1-Jzql69JqzdkPwyL6nk)

**Demonstração:** **Tela quando salvar mídia**
![Salvo](https://private-user-images.githubusercontent.com/338642720/722870048-5ab7e133-0426-425d-b4a8-ac1c86eec76d.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTU5OTUzNjEsIm5iZiI6MTc5NTk5NTA2MSwicGF0aCI6Ii8zMzg2NDI3MjAvNzIyODcwMDQ4LTVhYjdlMTMzLTA0MjYtNDI1ZC1iNGE4LWFjMWM4NmVlYzc2ZC5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMTI5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTEyOVQyMzMxMDFaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1hMmVkN2RiMmQ1ZTQwMTk0NzQzYWY0MzI1YjA1ZjI4YzYyODJkNmJlYTM2MDIxYjhkY2UyYTJiNTFmNGFiM2Q2JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.HOLe9VEpd7q1AJWx9aN-bNGvo9MICp0tftN8-qhfSEI)
