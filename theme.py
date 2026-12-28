"""Design tokens and CSS for Spreadsheet Studio."""
CSS = """<style>
:root{--bg:#F7F7F5;--side:#F1F1ED;--surface:#fff;--soft:#F5F5F2;--text:#222620;--dim:#777C74;--mute:#A0A49C;
--line:#E7E8E2;--accent:#526B57;--hover:#405744;--tint:#EAF0EA;--ok:#477C59;--warn:#B58A48;--err:#B65C52}
.stApp,.stApp input,.stApp textarea,.stApp button p{font-family:Inter,Geist,"Segoe UI",system-ui,sans-serif}
.stApp{background:var(--bg);color:var(--text)}
header[data-testid=stHeader]{background:transparent}
.block-container{max-width:1200px;padding:2.6rem 40px 4rem}
[data-testid=stSidebar]{background:var(--side);border-right:1px solid var(--line)}
[data-testid=stSidebar][aria-expanded=true]{min-width:240px;max-width:240px}
h1.title{font-size:28px;font-weight:500;letter-spacing:-.02em;padding:0;margin:2px 0}
.label{font-size:11px;font-weight:600;letter-spacing:.07em;color:var(--dim);text-transform:uppercase}
.dim{color:var(--dim);font-size:13px}.meta{color:var(--dim);font-size:12px}
.brand{display:flex;gap:10px;align-items:center;font-size:16px;font-weight:600;margin-bottom:18px}
.side{font-size:12px;border-top:1px solid var(--line);padding-top:14px;margin-top:14px;overflow-wrap:anywhere}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:7px;background:var(--mute)}
.dot.ok{background:var(--ok)}.dot.warn{background:var(--warn)}.dot.err{background:var(--err)}
.stButton button,.stDownloadButton button,.stFormSubmitButton button,[data-testid=stPopover] button{border-radius:7px;border-color:var(--line);min-height:36px;transition:background .15s}
button[kind^=primary]{background:var(--accent);border-color:var(--accent);color:#fff}
button[kind^=primary]:hover{background:var(--hover);border-color:var(--hover);color:#fff}
button:disabled{opacity:.5}
button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.st-key-nav button{justify-content:flex-start;background:transparent;border:0;color:var(--dim)}
.st-key-nav button>div{justify-content:flex-start}
.st-key-nav button[kind=primary],.st-key-nav button[kind=primary]:hover{background:var(--tint);color:var(--hover);box-shadow:inset 3px 0 var(--accent)}
.st-key-empty{max-width:640px;margin:28px auto 0}
[data-testid=stFileUploaderDropzone]{background:var(--soft);border:1px dashed var(--mute);border-radius:10px;padding:26px}
[data-testid=stForm]{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:18px}
.stTextArea [data-baseweb=textarea]{border-radius:8px}
.explore{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);margin-top:10px}
.explore div{padding:12px 14px 0 0;font-size:13px}
.filebar{border-bottom:1px solid var(--line);padding-bottom:10px;overflow-wrap:anywhere}.filebar b{font-size:17px}
.grid{overflow:auto;max-height:420px;background:var(--surface);border:1px solid var(--line);border-radius:8px}
.grid table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums;margin:0}
.grid th,.grid td{border:0;border-bottom:1px solid var(--line);padding:8px 14px;text-align:left;white-space:nowrap;max-width:420px;overflow:hidden;text-overflow:ellipsis}
.grid th{position:sticky;top:0;background:var(--soft);font-size:12px;font-weight:600}
.grid tr:hover td{background:var(--soft)}
.grid .num{text-align:right}.grid .null{color:var(--mute)}
.big{font-size:38px;font-weight:500;letter-spacing:-.02em;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.big.text{font-size:20px}
.question{font-size:18px;font-weight:600;margin:2px 0 8px}
.note{border-left:3px solid var(--err);padding:8px 14px;background:var(--surface);font-size:13px}
[data-testid=stExpander] details{border-color:var(--line);border-radius:8px;background:var(--surface)}
[data-testid=stCode] pre{background:#F2F3F0;max-height:340px;font-size:12.5px}
@media(max-width:1100px){.block-container{padding-left:24px;padding-right:24px}
[data-testid=stSidebar][aria-expanded=true]{min-width:210px;max-width:210px}}
@media(max-width:640px){.block-container{padding:3.5rem 14px}.explore{grid-template-columns:1fr}.big{font-size:30px}}
</style>"""
