import streamlit as st
from pathlib import Path
import os

st.title("CRUD File Manager")

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "View Files",
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File"
    ]
)


def get_all_files():
    p = Path('.')
    return list(p.rglob('*'))


if menu == "View Files":

    st.subheader("All Files and Folders")

    files = get_all_files()

    for index, file in enumerate(files):
        st.write(f"{index+1} - {file}")


elif menu == "Create File":

    st.subheader("Create File")

    file_name = st.text_input("Enter file name")

    content = st.text_area("Enter file content")

    if st.button("Create"):

        p = Path(file_name)

        if p.exists():
            st.error("File already exists")

        else:
            with open(file_name, 'w') as file:
                file.write(content)

            st.success("File created successfully")


elif menu == "Read File":

    st.subheader("Read File")

    file_name = st.text_input("Enter file name")

    if st.button("Read"):

        p = Path(file_name)

        if p.exists():

            with open(file_name, 'r') as file:
                st.text(file.read())

        else:
            st.error("File not found")


elif menu == "Update File":

    st.subheader("Update File")

    file_name = st.text_input("Enter file name")

    option = st.radio(
        "Select update type",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter new content")

    if st.button("Update"):

        p = Path(file_name)

        if p.exists():

            if option == "Overwrite":

                with open(file_name, 'w') as file:
                    file.write(content)

            else:

                with open(file_name, 'a') as file:
                    file.write(content)

            st.success("File updated successfully")

        else:
            st.error("File not found")


elif menu == "Delete File":

    st.subheader("Delete File")

    file_name = st.text_input("Enter file name")

    if st.button("Delete"):

        p = Path(file_name)

        if p.exists():

            os.remove(p)

            st.success("File deleted successfully")

        else:
            st.error("File not found")


elif menu == "Rename File":

    st.subheader("Rename File")

    file_name = st.text_input("Enter old file name")

    new_name = st.text_input("Enter new file name")

    if st.button("Rename"):

        p = Path(file_name)

        if p.exists():

            p.rename(new_name)

            st.success("File renamed successfully")

        else:
            st.error("File not found")