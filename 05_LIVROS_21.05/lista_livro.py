# INTEGRANTES: IGOR CRUZ E GUILHERME SANTOS

import pandas as pd
import streamlit as st
import os

if not os.path.exists("livros.csv"):

    colunas = ['Título', 'Autor', 'Gênero', 'Ano']
    livros = pd.DataFrame(columns=colunas)

    livros.to_csv("livros.csv", index=False)

with st.sidebar:
    st.title('Lista de Livros')
    st.write('Aqui você pode encontrar uma lista de livros recomendados para leitura.')

    st.divider()

    st.header("Filtros")

    filtro_genenro = st.multiselect(
        label="Filtrar por gênero",
        options=["Ficção", "Não-ficção", "Fantasia", "Romance", "Terror", "Drama", "Outros"],
        key="filtro_genero"
    )

    filtro_ano = st.selectbox(
        label="Filtrar por ano de publicação",
        options=["Todos", "Antes de 1950", "1950-2000", "Depois de 2000"],
        key="filtro_ano"
    )

st.header("Cadastro de livros")

titulo = st.text_input(label="Título do livro", key="titulo")
autor = st.text_input(label="Autor do livro", key="autor")

genero = st.selectbox(
    label="Gênero",
    options=["Ficção", "Não-ficção", "Fantasia", "Romance", "Terror", "Drama", "Outros"],
    key="genero"
)

ano = st.text_input(label="Ano de publicação", key="Ano")

st.divider()

if st.button("Adicionar livro à lista"):

    if not titulo or not autor or not ano:
        st.error("Por favor, preencha todos os campos antes de adicionar o livro.")

    else:

        novo_livro = pd.DataFrame({
            'Título': [titulo],
            'Autor': [autor],
            'Gênero': [genero],
            'Ano': [ano]
        })

        df = pd.read_csv("livros.csv")

        df = pd.concat([df, novo_livro], ignore_index=True)

        df.to_csv("livros.csv", index=False)

        st.success("O livro foi cadastrado com sucesso")

st.header("Lista de livros cadastrados")

livros = pd.read_csv("livros.csv")

if filtro_genenro:
    livros = livros[livros["Gênero"].isin(filtro_genenro)]

if filtro_ano != "Todos":
    if filtro_ano == "Antes de 1950":
        livros = livros[livros["Ano"].astype(int) < 1950]
    elif filtro_ano == "1950-2000":
        livros = livros[(livros["Ano"].astype(int) >= 1950) & (livros["Ano"].astype(int) <= 2000)]
    elif filtro_ano == "Depois de 2000":
        livros = livros[livros["Ano"].astype(int) > 2000]

st.dataframe(livros, use_container_width=True)