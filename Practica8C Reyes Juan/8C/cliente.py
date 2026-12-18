"""Práctica 8C. Cliente horizontal con dos formularios REST."""
import queue
import threading
import tkinter as tk
from tkinter import ttk
from consumidor import consumir, mensaje

FONDO = '#f7f5f1'
TINTA = '#25221f'
GRIS = '#645f59'
NARANJA = '#ff792e'
BORDE = '#dedad4'


def fuente(px, peso='normal'):
    return ('Arial', -px, peso)


def etiqueta(padre, texto, px=14, color=TINTA, peso='normal'):
    return tk.Label(padre, text=texto, bg=padre['bg'], fg=color,
                    font=fuente(px, peso), padx=0, pady=0, bd=0)


def entrada(padre, variable):
    caja = tk.Frame(padre, bg='#fcfbfa', highlightthickness=1,
                    highlightbackground=BORDE, highlightcolor=NARANJA)
    campo = tk.Entry(caja, textvariable=variable, width=10, font=fuente(16),
                     fg=TINTA, bg=caja['bg'], relief='flat', selectbackground='#b64406')
    campo.pack(fill='x', padx=10, pady=7)
    campo.bind('<FocusIn>', lambda _: caja.configure(highlightbackground=NARANJA))
    campo.bind('<FocusOut>', lambda _: caja.configure(highlightbackground=BORDE))
    return caja


class Cliente(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Práctica 8C  ·  Pagos y compras')
        self.configure(bg=FONDO)
        self.geometry('1060x610')
        self.minsize(860, 565)
        self.cola = queue.Queue()
        self.botones = []
        cabecera = tk.Frame(self, bg=TINTA, padx=24, pady=16)
        cabecera.pack(fill='x')
        marca = etiqueta(cabecera, '8C', 21, TINTA, 'bold')
        marca.configure(bg=NARANJA, padx=10, pady=8)
        marca.pack(side='left')
        etiqueta(cabecera, 'Pagos y compras', 24, 'white', 'bold').pack(side='left', padx=14)
        self.url = tk.StringVar(value='http://127.0.0.1:8080')
        direccion = entrada(cabecera, self.url)
        direccion.winfo_children()[0].configure(width=25, font=fuente(14))
        direccion.pack(side='right')
        etiqueta(cabecera, 'Servidor REST', 14, '#ffcca6').pack(side='right', padx=12)

        self.paneles = tk.Frame(self, bg=FONDO)
        self.paneles.pack(fill='x', padx=24, pady=(20, 16))
        self.paneles.columnconfigure((0, 1), weight=1, uniform='operacion')
        self.pago = self.formulario('Pagar', [
            ('numero_tarjeta', 'Número de tarjeta', '123456789'),
            ('nombre', 'Titular', 'Juan Perez'),
            ('monto', 'Monto', '1000'), ('codigo_CVV', 'Código CVV', '456')])
        self.compra = self.formulario('Comprar', [
            ('id_producto', 'ID del producto', '101'), ('precio', 'Precio unitario', '250'),
            ('numero_productos', 'Cantidad', '4'), ('total', 'Total', '1000')])

        fila = tk.Frame(self, bg=FONDO)
        fila.pack(fill='x', padx=24, pady=(0, 9))
        etiqueta(fila, 'Historial de respuestas', 17, TINTA, 'bold').pack(side='left')
        etiqueta(fila, 'Simulación  ·  Usa solo datos ficticios', 13, GRIS).pack(side='right')
        caja = tk.Frame(self, bg='white', highlightbackground=BORDE, highlightthickness=1)
        caja.pack(fill='both', expand=True, padx=24, pady=(0, 20))
        self.historial = tk.Text(caja, height=4, state='disabled', wrap='word',
                                 font=('Courier New', -14), bg='white', fg=TINTA,
                                 padx=15, pady=10, spacing3=5, bd=0, highlightthickness=0)
        barra = ttk.Scrollbar(caja, command=self.historial.yview)
        self.historial.configure(yscrollcommand=barra.set)
        barra.pack(side='right', fill='y')
        self.historial.pack(fill='both', expand=True)
        self.historial.tag_configure('ok', foreground='#126343')
        self.historial.tag_configure('fallo', foreground='#ab340c')
        self.after(75, self.recibir)

    def formulario(self, operacion, campos):
        pago = operacion == 'Pagar'
        marco = tk.Frame(self.paneles, bg='white', highlightbackground=BORDE,
                         highlightthickness=1, padx=19, pady=17)
        marco.grid(row=0, column=0 if pago else 1, sticky='nsew',
                   padx=(0, 9) if pago else (9, 0))
        marco.columnconfigure((0, 1), weight=1, uniform='campo')
        titulo = tk.Frame(marco, bg='white')
        titulo.grid(row=0, column=0, columnspan=2, sticky='ew', pady=(0, 15))
        icono = tk.Canvas(titulo, width=36, height=36, bg='#ffebdc', highlightthickness=0)
        icono.pack(side='left')
        trazo = '#ba4300'
        if pago:
            icono.create_rectangle(7, 10, 29, 26, outline=trazo, width=2)
            icono.create_line(7, 15, 29, 15, fill=trazo, width=3)
            icono.create_line(11, 21, 17, 21, fill=trazo, width=2)
        else:
            icono.create_line(5, 8, 10, 8, 14, 22, 26, 22, 29, 12, 12, 12,
                              fill=trazo, width=2)
            for x in (15, 25):
                icono.create_oval(x-2, 25, x+2, 29, fill=trazo, outline='')
        etiqueta(titulo, 'Pago con tarjeta' if pago else 'Compra de producto',
                 19, TINTA, 'bold').pack(side='left', padx=10)
        variables = {}
        for i, (clave, nombre, valor) in enumerate(campos):
            fila, col = divmod(i, 2)
            margen = (0, 8) if col == 0 else (8, 0)
            etiqueta(marco, nombre, 14, GRIS).grid(row=1+fila*2, column=col,
                                                  sticky='w', padx=margen)
            variables[clave] = tk.StringVar(value=valor)
            entrada(marco, variables[clave]).grid(row=2+fila*2, column=col, sticky='ew',
                                                  padx=margen, pady=(5, 13))
        estado = etiqueta(marco, 'Pendiente', 13, GRIS, 'bold')
        estado.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        boton = tk.Button(marco, text=operacion, font=fuente(16, 'bold'), bg=NARANJA,
                          fg='#24180f', activebackground='#ff995b', relief='flat',
                          cursor='hand2', bd=0, pady=9, highlightthickness=0,
                          command=lambda: self.enviar(operacion, variables, estado))
        boton.grid(row=5, column=0, columnspan=2, sticky='ew', pady=(3, 0))
        self.botones.append(boton)
        return variables

    def enviar(self, operacion, variables, estado):
        datos = {clave: variable.get().strip() for clave, variable in variables.items()}
        url = self.url.get()
        for boton in self.botones:
            boton.configure(state='disabled')
        estado.configure(text='Consultando…', fg=GRIS)

        def trabajo():
            try:
                resultado = consumir(url, operacion, datos)
                texto = mensaje(operacion, resultado)
                registro = f'{operacion:<9} HTTP 200   {str(resultado).lower():<6}  {texto}'
            except Exception as exc:
                resultado = False
                texto = 'ERROR DE COMUNICACIÓN O DATOS'
                registro = f'{operacion}   {exc}'
            self.cola.put((estado, texto, registro, resultado))
        threading.Thread(target=trabajo, daemon=True).start()

    def recibir(self):
        try:
            estado, texto, registro, resultado = self.cola.get_nowait()
        except queue.Empty:
            pass
        else:
            estado.configure(text=texto, fg='#126343' if resultado else '#ab340c')
            self.historial.configure(state='normal')
            self.historial.insert('end', registro + '\n', 'ok' if resultado else 'fallo')
            self.historial.configure(state='disabled')
            self.historial.see('end-2c')
            for boton in self.botones:
                boton.configure(state='normal')
        self.after(75, self.recibir)


if __name__ == '__main__':
    Cliente().mainloop()
