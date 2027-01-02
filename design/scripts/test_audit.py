#!/usr/bin/env python3
"""Unit tests for structural, motion, and accessibility checks in audit.py."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit


def ids_for(code, suffix=".tsx"):
    return [rid for _, rid, _, _ in audit.audit_text(code, suffix)]


class TestModalDepthE15(unittest.TestCase):
    def test_nested_modal_flagged(self):
        code = """
        <Modal open={a} onClose={() => setA(false)}>
          <div className="p-4">
            <Modal open={b} onClose={() => setB(false)}>
              <p>Selecionar item</p>
            </Modal>
          </div>
        </Modal>
        """
        self.assertIn("E15", ids_for(code))

    def test_nested_dialog_alertdialog_flagged(self):
        code = """
        <Dialog>
          <DialogContent>
            <AlertDialog>
              <AlertDialogContent>Confirmar</AlertDialogContent>
            </AlertDialog>
          </DialogContent>
        </Dialog>
        """
        self.assertIn("E15", ids_for(code))

    def test_nested_role_dialog_flagged(self):
        code = '<div role="dialog"><div role="dialog">Inner</div></div>'
        self.assertIn("E15", ids_for(code, ".html"))

    def test_single_radix_dialog_ok(self):
        code = """
        <Dialog open={open}>
          <DialogTrigger>Abrir</DialogTrigger>
          <DialogContent>
            <DialogHeader><DialogTitle>Editar</DialogTitle></DialogHeader>
          </DialogContent>
        </Dialog>
        """
        self.assertNotIn("E15", ids_for(code))


class TestImageDimensionsE16(unittest.TestCase):
    def test_img_without_dimensions_flagged(self):
        code = '<img src="/foto.jpg" alt="Produto" />'
        self.assertIn("E16", ids_for(code))

    def test_img_with_h_auto_flagged(self):
        code = '<img src="/foto.jpg" className="w-full h-auto" alt="Produto" />'
        self.assertIn("E16", ids_for(code))

    def test_img_with_width_height_attrs_ok(self):
        code = '<img src="/foto.jpg" width={400} height={300} alt="Produto" />'
        self.assertNotIn("E16", ids_for(code))

    def test_img_with_aspect_class_ok(self):
        code = '<img src="/foto.jpg" className="w-full aspect-video object-cover" alt="Capa" />'
        self.assertNotIn("E16", ids_for(code))

    def test_img_with_size_or_wh_classes_ok(self):
        code = """
        <img src="/a.jpg" className="size-10" alt="A" />
        <img src="/b.jpg" className="w-12 h-12" alt="B" />
        <img src="/c.jpg" style={{ width: 48, height: 48 }} alt="C" />
        <img src="/d.jpg" className="absolute inset-0" alt="D" />
        """
        self.assertNotIn("E16", ids_for(code))


class TestSkeletonDivergenceE17(unittest.TestCase):
    def test_stack_skeleton_vs_grid_final_flagged(self):
        code = """
        export function Cards({ loading, items }) {
          if (loading) {
            return <div className="space-y-3"><Skeleton className="h-4 w-full" /></div>;
          }
          return <div className="grid grid-cols-3 gap-4">{items.map(i => <div key={i}>{i}</div>)}</div>;
        }
        """
        self.assertIn("E17", ids_for(code))

    def test_mismatched_grid_cols_flagged(self):
        code = """
        <section>
          {loading ? (
            <div className="grid grid-cols-2 gap-4"><Skeleton className="h-24" /></div>
          ) : (
            <div className="grid grid-cols-4 gap-4"><div /></div>
          )}
        </section>
        """
        self.assertIn("E17", ids_for(code))

    def test_div_skeleton_vs_table_final_flagged(self):
        code = """
        export function Orders({ loading }) {
          if (loading) return <div className="space-y-2"><Skeleton className="h-6 w-full" /></div>;
          return <table><tbody><tr><td>#1</td></tr></tbody></table>;
        }
        """
        self.assertIn("E17", ids_for(code))

    def test_monolithic_skeleton_vs_list_flagged(self):
        code = """
        export function Feed({ loading }) {
          if (loading) return <Skeleton className="h-64 w-full" />;
          return <ul><li>Item 1</li></ul>;
        }
        """
        self.assertIn("E17", ids_for(code))

    def test_matching_grid_skeleton_ok(self):
        code = """
        export function Cards({ loading }) {
          if (loading) {
            return <div className="grid grid-cols-3 gap-4"><Skeleton className="h-24" /></div>;
          }
          return (
            <div>
              <header className="grid grid-cols-2"><h1 /></header>
              <div className="grid grid-cols-3 gap-4"><div /></div>
            </div>
          );
        }
        """
        self.assertNotIn("E17", ids_for(code))

    def test_matching_table_skeleton_ok(self):
        code = """
        export function Orders({ loading }) {
          if (loading) return <table><tbody><tr><td><Skeleton className="h-4 w-20" /></td></tr></tbody></table>;
          return <table><tbody><tr><td>#1</td></tr></tbody></table>;
        }
        """
        self.assertNotIn("E17", ids_for(code))

    def test_standalone_skeleton_file_ok(self):
        code = '<div className="space-y-2"><Skeleton className="h-4 w-32" /></div>'
        self.assertNotIn("E17", ids_for(code))


class TestBadgePerListE19(unittest.TestCase):
    def test_static_list_all_badges_flagged(self):
        code = """
        <ul>
          <li>Pedido 1 <span class="badge">Ativo</span></li>
          <li>Pedido 2 <span class="badge">Ativo</span></li>
          <li>Pedido 3 <span class="badge">Pendente</span></li>
        </ul>
        """
        self.assertIn("E19", ids_for(code, ".html"))

    def test_static_list_exception_badge_ok(self):
        code = """
        <ul>
          <li>Pedido 1</li>
          <li>Pedido 2</li>
          <li>Pedido 3 <span class="badge">Atrasado</span></li>
          <li>Pedido 4</li>
        </ul>
        """
        self.assertNotIn("E19", ids_for(code, ".html"))

    def test_map_list_unconditional_badge_flagged(self):
        code = """
        <tbody>
          {rows.map((r) => (
            <tr key={r.id}>
              <td>{r.name}</td>
              <td><Badge>{r.status}</Badge></td>
            </tr>
          ))}
        </tbody>
        """
        self.assertIn("E19", ids_for(code))

    def test_map_list_conditional_badge_ok(self):
        code = """
        <tbody>
          {rows.map((r) => (
            <tr key={r.id}>
              <td>{r.name}</td>
              <td>{r.overdue && <Badge>Atrasado</Badge>}</td>
              <td>{r.blocked ? <Badge>Bloqueado</Badge> : null}</td>
            </tr>
          ))}
        </tbody>
        """
        self.assertNotIn("E19", ids_for(code))


class TestCssGlowB6(unittest.TestCase):
    def test_css_zero_offset_glow_flagged(self):
        self.assertIn("B6", ids_for(".btn { box-shadow: 0 0 32px rgba(139,92,246,.5); }", ".css"))
        self.assertIn("B6", ids_for('<div className="shadow-[0_0_24px_#7c3aed]" />'))
        self.assertIn("B6", ids_for(".icon { filter: drop-shadow(0 0 12px cyan); }", ".css"))

    def test_normal_offset_shadow_ok(self):
        self.assertNotIn("B6", ids_for(".card { box-shadow: 0 4px 12px rgba(0,0,0,.08); }", ".css"))


class TestGenericButtonE25(unittest.TestCase):
    def test_generic_button_labels_flagged(self):
        self.assertIn("E25", ids_for("<button>OK</button>", ".html"))
        self.assertIn("E25", ids_for("<Button><Check /> Confirmar</Button>"))
        self.assertIn("E25", ids_for('<button type="submit">Submit</button>'))

    def test_specific_action_button_ok(self):
        self.assertNotIn("E25", ids_for("<button>Criar projeto</button>"))
        self.assertNotIn("E25", ids_for("<Button>Confirmar exclusão</Button>"))


class TestFontSizeCountE26(unittest.TestCase):
    def test_card_with_five_font_sizes_flagged(self):
        code = """
        <article className="rounded-xl border p-4">
          <span className="text-xs">Cat</span>
          <p className="text-sm">Sub</p>
          <p className="text-base">Desc</p>
          <h3 className="text-lg">Titulo</h3>
          <strong className="text-2xl">R$ 199</strong>
        </article>
        """
        self.assertEqual(ids_for(code).count("E26"), 1)

    def test_card_with_three_font_sizes_ok(self):
        code = """
        <article className="rounded-xl border p-4">
          <span className="text-xs">Cat</span>
          <h3 className="text-base font-semibold">Titulo</h3>
          <p className="text-sm">Desc</p>
          <strong className="text-base">R$ 199</strong>
        </article>
        """
        self.assertNotIn("E26", ids_for(code))


class TestUnusualCharsE27(unittest.TestCase):
    def test_ornamental_chars_and_ui_emdash_flagged(self):
        self.assertIn("E27", ids_for("<div>✦ Destaque</div>", ".html"))
        self.assertIn("E27", ids_for("<span>§ Novo</span>", ".html"))
        self.assertIn("E27", ids_for("<h2>Recursos — Visão geral</h2>", ".html"))

    def test_editorial_paragraph_emdash_ok(self):
        self.assertNotIn("E27", ids_for("<p>Prosa editorial — com travessão normal.</p>", ".html"))
        self.assertNotIn("E27", ids_for("## Titulo — em markdown", ".md"))


class TestZeroMetricCardE30(unittest.TestCase):
    def test_kpi_card_zero_flagged(self):
        code = """
        <div className="rounded-lg border p-4">
          <p className="text-sm text-gray-500">Cancelled</p>
          <p className="text-2xl font-bold">0</p>
        </div>
        """
        self.assertIn("E30", ids_for(code))

    def test_shadcn_card_zero_flagged(self):
        code = """
        <Card>
          <CardTitle>Cancelados</CardTitle>
          <CardContent>0%</CardContent>
        </Card>
        """
        self.assertIn("E30", ids_for(code))

    def test_nonzero_kpi_and_table_zero_ok(self):
        kpi = '<div className="rounded-lg border p-4"><p>Ativos</p><p>14</p></div>'
        tbl = "<table><tr><td>Cancelados</td><td>0</td></tr></table>"
        self.assertNotIn("E30", ids_for(kpi))
        self.assertNotIn("E30", ids_for(tbl, ".html"))


class TestMotionChecks(unittest.TestCase):
    def test_overshoot_e9_positive_y(self):
        self.assertIn("E9", ids_for(".box { transition: transform 300ms cubic-bezier(0.34, 1.56, 0.64, 1); }", ".css"))
        self.assertNotIn("E9", ids_for(".box { transition: transform 300ms cubic-bezier(0.22, 0.8, 0.2, 1); }", ".css"))
        self.assertNotIn("E9", ids_for(".box { transition: transform 300ms cubic-bezier(0.16, 1, 0.3, 1); }", ".css"))

    def test_linear_transition_e47(self):
        self.assertIn("E47", ids_for(".btn { transition: transform 250ms linear; }", ".css"))
        self.assertIn("E47", ids_for('<button className="transition ease-linear">Salvar</button>'))
        self.assertNotIn("E47", ids_for(".bg { background: linear-gradient(red, blue); }", ".css"))
        self.assertNotIn("E47", ids_for('<svg className="animate-spin ease-linear" />'))

    def test_duration_out_of_table_e48(self):
        self.assertIn("E48", ids_for(".panel { transition-duration: 1200ms; }", ".css"))
        self.assertIn("E48", ids_for(".panel { transition: opacity 1.5s ease; }", ".css"))
        self.assertIn("E48", ids_for('<div className="transition duration-1000" />'))
        self.assertIn("E48", ids_for('<div className="transition duration-[20ms]" />'))
        self.assertNotIn("E48", ids_for('<div className="transition duration-300" />'))
        self.assertNotIn("E48", ids_for('<div className="transition duration-300 motion-reduce:duration-0" />'))
        self.assertNotIn("E48", ids_for(".skel { animation: shimmer 1.6s linear infinite; }", ".css"))

    def test_overshoot_on_text_e49(self):
        self.assertIn("E49", ids_for('<span className="animate-bounce">Novo</span>'))
        self.assertIn(
            "E49",
            ids_for('<h2 style={{ transitionTimingFunction: "cubic-bezier(0.34, 1.56, 0.64, 1)" }}>Titulo</h2>'),
        )
        card_ids = ids_for('<div className="transition" style={{ transitionTimingFunction: "cubic-bezier(0.34, 1.56, 0.64, 1)" }}>Card</div>')
        self.assertNotIn("E49", card_ids)
        self.assertIn("E9", card_ids)
        self.assertNotIn("E49", ids_for('<span className="transition duration-250">Ok</span>'))



class TestA11yChecks(unittest.TestCase):
    def test_img_without_alt_e50(self):
        self.assertIn("E50", ids_for('<img src="x.jpg" width="10" height="10" />', ".html"))
        self.assertNotIn("E50", ids_for('<img src="x.jpg" alt="" width="10" height="10" />', ".html"))
        self.assertNotIn("E50", ids_for('<img src="x.jpg" alt="Produto" width="10" height="10" />', ".html"))

    def test_input_without_label_e51(self):
        self.assertIn("E51", ids_for('<input type="text" placeholder="Nome" />', ".html"))
        self.assertNotIn("E51", ids_for('<label for="n">Nome</label><input id="n" type="text" />', ".html"))
        self.assertNotIn("E51", ids_for('<label>Nome <input type="text" /></label>', ".html"))
        self.assertNotIn("E51", ids_for('<input type="search" aria-label="Buscar" />', ".html"))
        self.assertNotIn("E51", ids_for('<input type="hidden" name="token" />', ".html"))
        self.assertIn("E51", ids_for('<select name="uf"><option>RS</option></select>', ".html"))

    def test_button_link_without_name_e52(self):
        self.assertIn("E52", ids_for('<button><svg aria-hidden="true"></svg></button>', ".html"))
        self.assertIn("E52", ids_for('<a href="/x"><svg></svg></a>', ".html"))
        self.assertNotIn("E52", ids_for('<button aria-label="Fechar"><svg></svg></button>', ".html"))
        self.assertNotIn("E52", ids_for('<button>Salvar</button>', ".html"))
        self.assertNotIn("E52", ids_for('<a href="/x"><img src="i.png" alt="Inicio" width="1" height="1" /></a>', ".html"))

    def test_html_without_lang_e53(self):
        self.assertIn("E53", ids_for('<html><body>x</body></html>', ".html"))
        self.assertNotIn("E53", ids_for('<html lang="pt-BR"><body>x</body></html>', ".html"))

    def test_positive_tabindex_e54(self):
        self.assertIn("E54", ids_for('<div tabindex="3">x</div>', ".html"))
        self.assertNotIn("E54", ids_for('<div tabindex="0">x</div><div tabindex="-1">y</div>', ".html"))

    def test_redundant_role_and_hidden_focusable_e55(self):
        self.assertIn("E55", ids_for('<button role="button">Salvar</button>', ".html"))
        self.assertIn("E55", ids_for('<nav role="navigation">x</nav>', ".html"))
        self.assertIn("E55", ids_for('<button aria-hidden="true">x</button>', ".html"))
        self.assertNotIn("E55", ids_for('<div role="tablist">x</div>', ".html"))
        self.assertNotIn("E55", ids_for('<svg aria-hidden="true"></svg>', ".html"))

    def test_outline_none_without_substitute_e56(self):
        self.assertIn("E56", ids_for('.btn:focus { outline: none; }', ".css"))
        self.assertIn("E56", ids_for('<button class="outline-none">Salvar</button>', ".html"))
        self.assertNotIn("E56", ids_for(
            '.btn:focus { outline: none; } .btn:focus-visible { outline: 2px solid #000; }', ".css"))
        self.assertNotIn("E56", ids_for(
            '<button class="focus:outline-none focus:ring-2">Salvar</button>', ".html"))

    def test_contrast_declared_together_e57(self):
        # #777777 on white = 4.48:1 (fails); #767676 = 4.54:1 (passes)
        self.assertIn("E57", ids_for('.meta { color: #777777; background: #ffffff; }', ".css"))
        self.assertNotIn("E57", ids_for('.meta { color: #767676; background: #ffffff; }', ".css"))
        self.assertIn("E57", ids_for(
            '<p style="color: rgb(119,119,119); background-color: white">x</p>', ".html"))
        # texto grande: minimo 3:1
        self.assertNotIn("E57", ids_for(
            '.h { color: #777777; background: #fff; font-size: 28px; }', ".css"))
        # foreground only, no declared background: do not guess
        self.assertNotIn("E57", ids_for('.meta { color: #777777; }', ".css"))

    def test_blade_suffix_is_markup(self):
        self.assertIn("E50", ids_for('<img src="{{ $foto }}" />', ".php"))
        self.assertNotIn("E51", ids_for(
            '<label for="nome">Nome</label><input id="nome" wire:model="nome" />', ".php"))


class TestAuditCLI(unittest.TestCase):
    def test_cli_reports_structural_summary(self):
        sample = (
            '<Modal><Modal>x</Modal></Modal>\n'
            '<img src="x.png" alt="x" />\n'
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.tsx"
            p.write_text(sample)
            res = subprocess.run(
                [sys.executable, "-I", str(Path(__file__).resolve().parent / "audit.py"), str(p)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 0)
            self.assertIn("[E15]", res.stdout)
            self.assertIn("[E16]", res.stdout)
            self.assertIn("Summary:", res.stdout)
            self.assertIn("E15", res.stdout.split("Summary:")[1])
            self.assertIn("E16", res.stdout.split("Summary:")[1])


class TestNeverShipMotionE58toE61(unittest.TestCase):
    def test_transition_all_e58(self):
        self.assertIn("E58", ids_for(".btn { transition: all 200ms ease-out; }", ".css"))
        self.assertIn("E58", ids_for('<button class="transition-all duration-200">Save</button>', ".html"))
        self.assertNotIn("E58", ids_for(".btn { transition: transform 200ms ease-out; }", ".css"))

    def test_scale_zero_e59(self):
        self.assertIn("E59", ids_for(".pop { transform: scale(0); }", ".css"))
        self.assertIn("E59", ids_for('<div class="scale-0 opacity-0"></div>', ".html"))
        self.assertNotIn("E59", ids_for(".pop { transform: scale(0.95); opacity: 0; }", ".css"))

    def test_ease_in_e60(self):
        self.assertIn("E60", ids_for(".pop { transition: transform 200ms ease-in; }", ".css"))
        self.assertNotIn("E60", ids_for(".pop { transition: transform 200ms ease-in-out; }", ".css"))
        self.assertNotIn("E60", ids_for(".pop { transition: transform 200ms ease-out; }", ".css"))

    def test_ungated_hover_transform_e61(self):
        self.assertIn("E61", ids_for(".card:hover { transform: translateY(-2px); }", ".css"))
        gated = "@media (hover: hover) and (pointer: fine) { .card:hover { transform: translateY(-2px); } }"
        self.assertNotIn("E61", ids_for(gated, ".css"))


if __name__ == "__main__":
    unittest.main()
