import flet as ft
# IMPORT YOU CREATE TABLE
from myaction import create_table
from datatable import mytable,tb,calldb
import sqlite3
conn = sqlite3.connect("db/dbone.db",check_same_thread=False)

def app_sql(page:ft.Page):

	# AND RUN SCRIPT FOR CREATE TABLE WHEN FLET FIRST RUN
	create_table()

	page.scroll = "auto"

	def showInput(e):
		inputcon.offset = ft.Offset(0,0)
		page.update()

	def hidecon(e):
		inputcon.offset = ft.Offset(2,0)
		page.update()

	def savedata(e):
		try:
			# INPUT TO DATABASE
			c = conn.cursor()
			c.execute("INSERT INTO users (name,age,contact,email,address,gender) VALUES(?,?,?,?,?,?)",(name.value,age.value,contact.value,email.value,address.value,gender.value))
			conn.commit()
			print("success")

			# AND SLIDE RIGHT AGAIN IF FINAL INPUT SUUCESS
			inputcon.offset = ft.Offset(2,0)

			# ADD SNACKBAR IF SUCCESS INPUT TO DATABASE

			page.snack_bar = ft.SnackBar(
				ft.Text("success INPUT"),
				bgcolor="green"
				)

			page.snack_bar.open = True

			# REFRESH TABLE
			tb.rows.clear()
			calldb()
			tb.update()
			page.update()


		except Exception as e:
			print(e)

	# CREATE FIELD FOR INPUT

	name = ft.TextField(label="name")
	age = ft.TextField(label="age")
	contact = ft.TextField(label="contact")
	email = ft.TextField(label="email")
	address = ft.TextField(label="address")
	gender = ft.RadioGroup(content=ft.Column([
		ft.Radio(value="man",label="man"),
		ft.Radio(value="woman",label="woman")

		]))

	# CREATE MODAL INPUT FOR ADD NEW DATA
	inputcon = ft.Card(
		# ADD SLIDE LEFT EFFECT
		offset = ft.Offset(2,0),
		animate_offset = ft.Animation(600,curve="easeIn"),
		elevation=30,
		content=ft.Container(
			content=ft.Column([
				ft.Row([
				ft.Text("Add new data",size=20,weight="bold"),
				ft.IconButton(icon="close",icon_size=30,
				on_click=hidecon
					),
					]),
				name,
				age,
				contact,
				email,
				gender,
				address,
				ft.FilledButton("save data",
				on_click=savedata
					)

			])

		)

		)


	page.add(
	ft.Column([
		ft.Text("Конфигурация и настройка видео_камеры",size=30,weight="bold"),
		ft.ElevatedButton("добавление новой камеры",
		on_click=showInput
		),
		mytable,
		# AND DIALOG FOR ADD DATA
		inputcon


		# NOTICE IF YOU ERROR
		# DISABLE import Datatable like this
		])

		)

ft.app(target=app_sql)