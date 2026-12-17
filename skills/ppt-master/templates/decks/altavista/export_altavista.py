"""AltaVista only. Compile standalone SVG paths when compact projection omitted both native fields."""
from pathlib import Path
import runpy, sys
scripts = Path(__file__).resolve().parents[3] / 'scripts'
tool = sys.argv.pop(1)
if tool not in ('template_preview_pptx.py', 'svg_to_pptx.py'):
    raise SystemExit('Expected template_preview_pptx.py or svg_to_pptx.py')
sys.path.insert(0, str(scripts))
from svg_to_pptx.drawingml import elements
original = elements._build_preserved_custom_geom
def altavista_geometry(elem):
    if (elem.get('data-pptx-geometry-kind') == 'custom'
            and elem.get('data-pptx-part') == 'geometry'
            and elem.get('d') and all(elem.get('data-pptx-'+k) is None
            for k in ('custgeom', 'custgeom-ref', 'geometry-sha256'))):
        return None
    return original(elem)
elements._build_preserved_custom_geom = altavista_geometry
runpy.run_path(str(scripts / tool), run_name='__main__')
