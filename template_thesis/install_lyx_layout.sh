

DIR="$( cd "$( dirname "$0" )" && pwd )"

rm $HOME/.lyx/layouts/mythesis.layout

ln -svf $DIR/mythesis.layout $HOME/.lyx/layouts/mythesis.layout


ln -svf $DIR $HOME/texmf/tex/latex/thesis_template

texhash $HOME/texmf
