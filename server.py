from flask import Flask,render_template

app = Flask(__name__)


pokedex = [
  {
    'code': '0448',
    'name': 'Lucario',
    'height': '3\' 11\"',
    'weight': '119.0 lbs',
    'detail': 'By reading the auras of all things, it can tell how others are feeling from over half a mile away.',
    'image': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/448.png'
  },
  {
    'code': '0643',
    'name': 'Reshiram',
    'height': '10\' 06\"',
    'weight': '727.5 lbs',
    'detail': 'This legendary Pokémon can scorch the world with fire. It helps those who want to build a world of truth.',
    'image': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/643.png'
  },
  {
    'code': '0644',
    'name': 'Zekrom',
    'height': '9\' 06\"',
    'weight': '760.6 lbs',
    'detail': 'This legendary Pokémon can scorch the world with lightning. It assists those who want to build an ideal world.',
    'image': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/644.png'
  }
  
  ]


@app.route('/')
def index():
  return render_template('index.html',title='Pokemon Home Page',pokedex=pokedex)

@app.route('/pokedex/new')
def new_pokemon():
  return render_template('new_pokemon.html',title='Add New Pokemon Page')

@app.route('/about')
def about():
  return render_template('about.html',title='About Page',name='Panadda Saiwaew')