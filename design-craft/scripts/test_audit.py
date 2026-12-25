#!/usr/bin/env python3
"""Testes das checagens estruturais (E15, E16, E17, E19) do audit.py."""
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
            self.assertIn("Resumo:", res.stdout)
            self.assertIn("E15", res.stdout.split("Resumo:")[1])
            self.assertIn("E16", res.stdout.split("Resumo:")[1])


if __name__ == "__main__":
    unittest.main()
