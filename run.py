from flask import Flask, redirect, render_template, url_for

app = Flask(
    __name__,
    template_folder='app/templates',
    static_folder='app/static'
)


COURSE_MODULES = [
    {
        'number': '01',
        'slug': 'fundamentos',
        'title': 'Introduccion a POO',
        'sections': [
            {
                'id': 'introduccion',
                'label': 'Introduccion',
                'template': 'courses/python/fundamentos/introduccion.html',
            },
            {
                'id': 'clases',
                'label': 'Clases',
                'template': 'courses/python/fundamentos/clases.html',
            },
            {
                'id': 'clase-persona',
                'label': 'Clase Persona',
                'template': 'courses/python/fundamentos/clase_persona.html',
            },
            {
                'id': 'clase-objeto',
                'label': 'Clase y Objeto',
                'template': 'courses/python/fundamentos/clase_objeto.html',
            }
        ],
    },
    {
        'number': '02',
        'slug': 'estructuras-control',
        'title': 'Estructuras de control',
        'sections': [
            {
                'id': 'condicionales',
                'label': 'Condicionales',
                'template': 'courses/python/estructuras_control/condicionales.html',
            },
            {
                'id': 'bucles',
                'label': 'Bucles',
                'template': 'courses/python/estructuras_control/bucles.html',
            },
            {
                'id': 'ejemplo-practico',
                'label': 'Ejemplo practico',
                'template': 'courses/python/estructuras_control/ejemplo_practico.html',
            },
        ],
    },
    {
        'number': '03',
        'slug': 'funciones',
        'title': 'Funciones',
        'sections': [
            {
                'id': 'funciones',
                'label': 'Definicion',
                'template': 'courses/python/funciones/definicion.html',
            },
            {
                'id': 'parametros',
                'label': 'Parametros',
                'template': 'courses/python/funciones/parametros.html',
            },
            {
                'id': 'retorno',
                'label': 'Valores de retorno',
                'template': 'courses/python/funciones/retorno.html',
            },
        ],
    },
    {
        'number': '04',
        'slug': 'buenas-practicas',
        'title': 'Buenas practicas',
        'sections': [
            {
                'id': 'legibilidad',
                'label': 'Legibilidad',
                'template': 'courses/python/buenas_practicas/legibilidad.html',
            },
            {
                'id': 'nombres',
                'label': 'Nombres claros',
                'template': 'courses/python/buenas_practicas/nombres.html',
            },
            {
                'id': 'resumen',
                'label': 'Resumen',
                'template': 'courses/python/buenas_practicas/resumen.html',
            },
        ],
    },
]

COURSE_MODULES_BY_SLUG = {
    module['slug']: module for module in COURSE_MODULES
}


@app.route('/')
def index():
    return render_template(
        'index.html',
        modules=COURSE_MODULES,
        active_module=COURSE_MODULES_BY_SLUG['fundamentos'],
    )


@app.route('/curso/<module_slug>')
def course_module(module_slug):
    active_module = COURSE_MODULES_BY_SLUG.get(module_slug)

    if active_module is None:
        return redirect(url_for('course_module', module_slug='fundamentos'))

    return render_template(
        'course_page.html',
        modules=COURSE_MODULES,
        active_module=active_module,
    )


if __name__ == '__main__':
    app.run(debug=True)
