from datetime import date
from uuid import uuid4

import altair as alt
import pandas as pd
import streamlit as st

ARCHIVO_DATOS = 'transacciones.csv'

categorias = ['Salud', 'Hogar', 'Transporte', 'Entretenimiento', 'Comida', 'Educación', 'Sueldo', 'Ejercicio', 'Ropa', 'Otros']

colores_categorias = {
    'Salud': "#10B981",
    'Hogar': "#69C4EE",
    'Transporte': "#E23D3DF9",
    'Entretenimiento': "#9469F7",
    'Comida': "#F1A848",
    'Educación': "#4464F1",
    'Ejercicio': '#205E32',
    'Ropa': "#ADE969",
    'Otros': '#6B7280',
}


class Transaccion:
    def __init__(
        self,
        descripcion: str,
        monto: float,
        fecha: date,
        categoria: str,
        tipo: str,
        id_transaccion: str | None = None,
    ):
        self.id = id_transaccion if id_transaccion else str(uuid4())
        self.descripcion = str(descripcion)
        self.monto = float(monto)
        self.fecha = fecha if isinstance(fecha, date) else pd.to_datetime(fecha).date()
        self.categoria = str(categoria)
        self.tipo = str(tipo)

    def es_gasto(self) -> bool:
        return self.tipo == 'Gasto'

    def es_ingreso(self) -> bool:
        return self.tipo == 'Ingreso'

    def a_dict(self) -> dict:
        return {
            'Descripcion': self.descripcion,
            'Monto': self.monto,
            'Fecha': self.fecha,
            'Categoria': self.categoria,
            'Tipo': self.tipo,
        }


class Cartera:
    def __init__(self, transacciones: list[Transaccion] | None = None):
        self.transacciones: list[Transaccion] = list(transacciones) if transacciones else []

    def __len__(self) -> int:
        return len(self.transacciones)

    def __bool__(self) -> bool:
        return bool(self.transacciones)

    def agregar(self, transaccion: Transaccion) -> None:
        self.transacciones.append(transaccion)

    def extender(self, nuevas_transacciones: list[Transaccion]) -> None:
        self.transacciones.extend(nuevas_transacciones)

    def eliminar_por_id(self, id_transaccion: str) -> None:
        self.transacciones = [t for t in self.transacciones if t.id != id_transaccion]

    def a_dataframe(self) -> pd.DataFrame:
        if not self.transacciones:
            return pd.DataFrame(columns=['Descripcion', 'Monto', 'Fecha', 'Categoria', 'Tipo'])
        return pd.DataFrame([t.a_dict() for t in self.transacciones])

    def rango_fechas(self) -> tuple[date, date]:
        if not self.transacciones:
            hoy = date.today()
            return hoy, hoy
        fechas = [t.fecha for t in self.transacciones]
        return min(fechas), max(fechas)

    def filtrar(self, categorias_seleccionadas: list[str], fecha_desde: date, fecha_hasta: date) -> 'Cartera':
        filtradas = [
            t for t in self.transacciones
            if t.categoria in categorias_seleccionadas
            and fecha_desde <= t.fecha <= fecha_hasta
        ]
        return Cartera(filtradas)

    def calcular_resumen(self) -> dict[str, float]:
        df = self.a_dataframe()
        ingresos_df = df[df['Tipo'] == 'Ingreso']
        gastos_df = df[df['Tipo'] == 'Gasto']

        ingresos = float(ingresos_df['Monto'].sum()) if not ingresos_df.empty else 0.0
        gastos = float(gastos_df['Monto'].sum()) if not gastos_df.empty else 0.0
        balance = ingresos - gastos
        gasto_promedio = float(gastos_df['Monto'].mean()) if len(gastos_df) > 0 else 0.0

        return {
            'ingresos': ingresos,
            'gastos': gastos,
            'balance': balance,
            'gasto_promedio': gasto_promedio,
        }

    def tiene_gastos(self) -> bool:
        return any(t.es_gasto() for t in self.transacciones)

    def gastos_por_categoria(self) -> pd.DataFrame:
        df = self.a_dataframe()
        gastos_df = df[df['Tipo'] == 'Gasto']
        if gastos_df.empty:
            return pd.DataFrame(columns=['Categoria', 'Monto', 'Porcentaje'])

        gastos_total = float(gastos_df['Monto'].sum())
        agrupado = gastos_df.groupby('Categoria')['Monto'].sum().reset_index()
        agrupado['Porcentaje'] = (agrupado['Monto'] / gastos_total) * 100
        return agrupado

    def gastos_por_fecha(self) -> pd.Series:
        df = self.a_dataframe()
        gastos_df = df[df['Tipo'] == 'Gasto']
        if gastos_df.empty:
            return pd.Series(dtype='float64')
        return gastos_df.groupby('Fecha')['Monto'].sum().sort_index()

    def guardar_csv(self, ruta_archivo: str = ARCHIVO_DATOS) -> None:
        df = self.a_dataframe()
        df.to_csv(ruta_archivo, index=False)

    @classmethod
    def cargar_csv(cls, ruta_archivo: str = ARCHIVO_DATOS) -> 'Cartera':
        try:
            df = pd.read_csv(ruta_archivo)
            transacciones = [
                Transaccion(
                    descripcion=fila['Descripcion'],
                    monto=fila['Monto'],
                    fecha=fila['Fecha'],
                    categoria=fila['Categoria'],
                    tipo=fila['Tipo'],
                )
                for _, fila in df.iterrows()
            ]
            return cls(transacciones)
        except Exception:
            return cls([])


def mostrar_titulos():
    st.title('Tracker de Finanzas Personales')
    st.write('Lleva el control de tus finanzas')
    st.caption('Versión 1.0')


def inicializar_estado():
    if 'cartera' not in st.session_state:
        st.session_state.cartera = Cartera.cargar_csv(ARCHIVO_DATOS)


def mostrar_formulario():
    with st.sidebar:
        with st.form('nueva_transaccion'):
            descripcion = st.text_input('Describe el gasto/ingreso: ', placeholder= 'Ej:  salario,  alquiler,  compras,  etc')
            monto = st.number_input('Monto: ', step= 1.0, min_value= 0.00, format= '%0.2f')
            fecha = st.date_input('Fecha: ')
            categoria = st.selectbox('Categoría', categorias)
            tipo = st.radio('Tipo', ['Ingreso', 'Gasto'], horizontal= True)
            enviado = st.form_submit_button('Agregar')

        if enviado:
            nueva = Transaccion(
                descripcion=descripcion,
                monto=monto,
                fecha=fecha,
                categoria=categoria,
                tipo=tipo,
            )
            st.session_state.cartera.agregar(nueva)
            st.success('Agregado con éxito')


def importar_csv():
    st.subheader('Importar CSV')
    archivo = st.file_uploader('Selecciona un archivo CSV', type=['csv'])
    importar = st.button('Importar CSV')

    if not importar:
        return

    if archivo is None:
        st.warning('Para importar hay que cargar un archivo CSV.')
        return

    try:
        df_csv = pd.read_csv(archivo)
    except Exception:
        st.error('Este no es un CSV válido.')
        return

    columnas_esperadas = ['Descripcion', 'Monto', 'Fecha', 'Categoria', 'Tipo']
    columnas_normalizadas = {col.strip().lower(): col for col in df_csv.columns}

    if list(df_csv.columns) != columnas_esperadas:
        if set(columnas_normalizadas.keys()) == {c.lower() for c in columnas_esperadas} and len(df_csv.columns) == len(columnas_esperadas):
            df_csv = df_csv.rename(columns={
                columnas_normalizadas['descripcion']: 'Descripcion',
                columnas_normalizadas['monto']: 'Monto',
                columnas_normalizadas['fecha']: 'Fecha',
                columnas_normalizadas['categoria']: 'Categoria',
                columnas_normalizadas['tipo']: 'Tipo',
            })[columnas_esperadas]
        else:
            st.error(
                'El CSV debe tener exactamente las columnas: '
                'Descripcion, Monto, Fecha, Categoria y Tipo.'
            )
            return

    nuevas_transacciones = []
    try:
        for _, fila in df_csv.iterrows():
            nuevas_transacciones.append(
                Transaccion(
                    descripcion=fila['Descripcion'],
                    monto=fila['Monto'],
                    fecha=fila['Fecha'],
                    categoria=fila['Categoria'],
                    tipo=fila['Tipo'],
                )
            )
    except Exception:
        st.error('Este no es un CSV válido o contiene datos con formato incorrecto en Fecha o Monto.')
        return

    st.session_state.cartera.extender(nuevas_transacciones)
    st.success(f'Se importaron {len(nuevas_transacciones)} transacciones exitosamente.')


def mostrar_filtros(cartera: Cartera):
    st.subheader('Filtros')
    categorias_seleccionadas = st.multiselect(
        'Categorías',
        options=categorias,
        default=categorias,
    )

    fecha_min, fecha_max = cartera.rango_fechas()
    fecha_desde = st.date_input('Desde', value=fecha_min)
    fecha_hasta = st.date_input('Hasta', value=fecha_max)

    return categorias_seleccionadas, fecha_desde, fecha_hasta


def mostrar_transacciones(cartera: Cartera):
    st.subheader('Transacciones: ')
    if cartera:
        df = cartera.a_dataframe()
        st.dataframe(df)

        st.markdown('**Eliminar transacción:**')
        for t in cartera.transacciones:
            col_info, col_btn = st.columns([5, 1])
            with col_info:
                st.write(f"{t.fecha} | {t.tipo} | {t.categoria} | {t.descripcion} — $ {t.monto:,.2f}")
            with col_btn:
                if st.button('Eliminar', key=f'eliminar_{t.id}'):
                    st.session_state.cartera.eliminar_por_id(t.id)
                    st.session_state.cartera.guardar_csv(ARCHIVO_DATOS)
                    st.rerun()

        csv_bytes = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label='Descargar transacciones',
            data=csv_bytes,
            file_name='mis_transacciones.csv',
            mime='text/csv',
        )
    else:
        st.info('No hay transacciones registradas.')


def mostrar_resumen(cartera: Cartera):
    if not cartera:
        st.info('Aún no hay transacciones registradas.')
        return

    resumen = cartera.calcular_resumen()

    fila1_col1, fila1_col2 = st.columns(2)
    fila1_col1.metric('Ingresos', f"$ {resumen['ingresos']:,.2f}")
    fila1_col2.metric('Gastos', f"$ {resumen['gastos']:,.2f}")

    fila2_col1, fila2_col2 = st.columns(2)
    fila2_col1.metric('Balance', f"$ {resumen['balance']:,.2f}")
    fila2_col2.metric('Gasto promedio', f"$ {resumen['gasto_promedio']:,.2f}")


def mostrar_analisis(cartera: Cartera):
    if not cartera:
        st.info('No hay gastos que analizar')
        return

    if not cartera.tiene_gastos():
        st.info('No hay gastos que analizar')
        return

    resumen = cartera.calcular_resumen()
    balance = resumen['balance']
    gastos_por_categoria = cartera.gastos_por_categoria()

    st.subheader('Distribución de gastos por categoría')

    grafico_circular = (
        alt.Chart(gastos_por_categoria)
        .mark_arc()
        .encode(
            theta=alt.Theta('Monto:Q'),
            color=alt.Color(
                'Categoria:N',
                title='Categoría',
                scale=alt.Scale(
                    domain=list(colores_categorias.keys()),
                    range=list(colores_categorias.values()),
                ),
            ),
            tooltip=[
                alt.Tooltip('Categoria:N', title='Categoría'),
                alt.Tooltip('Monto:Q', title='Monto ($)', format=',.2f'),
                alt.Tooltip('Porcentaje:Q', title='Porcentaje (%)', format='.1f'),
            ],
        )
    )
    st.altair_chart(grafico_circular, use_container_width=True)

    if balance >= 0:
        st.markdown(f"**Balance según ingresos:** :green[$ {balance:,.2f}]")
    else:
        st.markdown(f"**Balance según ingresos:** :red[$ {balance:,.2f}]")

    st.subheader('Gastos por fecha')
    gastos_por_fecha = cartera.gastos_por_fecha()
    st.line_chart(gastos_por_fecha)


mostrar_titulos()
inicializar_estado()
mostrar_formulario()

with st.sidebar:
    importar_csv()
    categorias_seleccionadas, fecha_desde, fecha_hasta = mostrar_filtros(st.session_state.cartera)

cartera_filtrada = st.session_state.cartera.filtrar(
    categorias_seleccionadas,
    fecha_desde,
    fecha_hasta,
)

tab_resumen, tab_movimientos, tab_analisis = st.tabs(['Resumen', 'Movimientos', 'Análisis'])

with tab_resumen:
    mostrar_resumen(cartera_filtrada)

with tab_movimientos:
    mostrar_transacciones(cartera_filtrada)

with tab_analisis:
    mostrar_analisis(cartera_filtrada)

st.session_state.cartera.guardar_csv(ARCHIVO_DATOS)