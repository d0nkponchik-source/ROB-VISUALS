  self.body=tk.Frame(self,bg=BG); self.body.pack(side="left",fill="both",expand=True)
 def clear(self):
  for w in self.body.winfo_children(): w.destroy()
 def head(self,t,sub):
  tk.Label(self.body,text=t.upper(),bg=BG,fg=WHITE,font=("Segoe UI",23,"bold")).pack(anchor="w",padx=28,pady=(24,2))
  tk.Label(self.body,text=sub,bg=BG,fg=MUTED,font=("Segoe UI",9)).pack(anchor="w",padx=29,pady=(0,18))
 def card(self):
  f=tk.Frame(self.body,bg=PANEL,highlightbackground="#333",highlightthickness=1); f.pack(fill="x",padx=28,pady=6); return f
 def label(self,p,t,c=WHITE,size=10,bold=False,**kw):
  return tk.Label(p,text=t,bg=PANEL,fg=c,font=("Segoe UI",size,"bold" if bold else "normal"),**kw)
 def btn(self,p,t,cmd,primary=True):
  return tk.Button(p,text=t,command=cmd,bg=RED if primary else "#292929",fg=WHITE,activebackground="#b91f2c",activeforeground=WHITE,relief="flat",bd=0,padx=14,pady=9,font=("Segoe UI",9,"bold"),cursor="hand2")
 def note(self,t="Settings and previews are saved in ROB VISUALS only. Applying them inside ROB RUN is not implemented because supported game configuration support has not been verified."):
  tk.Label(self.body,text=t,bg=BG,fg="#d0a34a",wraplength=800,justify="left",font=("Segoe UI",9)).pack(anchor="w",padx=29,pady=14)
 def page(self,p):
  self.clear()
  for n,b in self.nav.items(): b.configure(bg="#292929" if n==p else "#101010",fg=RED if n==p else WHITE)
  getattr(self,"p_"+({"Configs / Profiles":"profiles","Config Marketplace":"marketplace","Weapon Skins":"weapon","Character Skins":"character"}.get(p,p.lower()).replace(" ","_")))()
 def p_dashboard(self):
  self.head("Dashboard","Your ROB RUN companion")
  c=self.card(); self.label(c,"WELCOME TO ROB VISUALS",RED,11,True).pack(anchor="w",padx=20,pady=(18,4)); self.label(c,"Build your own visual setup.",WHITE,21,True).pack(anchor="w",padx=20)
  self.label(c,"Graphics • Stretch • Crosshair • Skins • Profiles",MUTED,9).pack(anchor="w",padx=20,pady=5)
  self.btn(c,"LAUNCH ROB RUN THROUGH STEAM",lambda:webbrowser.open("steam://run/4262460")).pack(anchor="w",padx=20,pady=16)
  self.btn(c,"OPEN PROJECT WEBSITE",lambda:webbrowser.open(SITE),False).pack(anchor="w",padx=20,pady=(0,18))
  self.note()
 def p_graphics(self):
  self.head("Graphics presets","Choose a local launcher preset")
  for n,d in [("Redux Graphics","Balanced preset concept"),("Potato Graphics","Low-detail performance concept"),("Custom Graphics","Personal preset placeholder")]:
   c=self.card(); self.label(c,n.upper(),RED if self.d["graphics"]==n else WHITE,12,True).pack(anchor="w",padx=18,pady=(12,2)); self.label(c,d,MUTED,9).pack(anchor="w",padx=18)
   self.btn(c,"SELECTED" if self.d["graphics"]==n else "SELECT",lambda x=n:self.setv("graphics",x,"Graphics"),self.d["graphics"]!=n).pack(anchor="e",padx=18,pady=10)
  self.note()
 def p_stretch(self):
  self.head("Stretch settings","Save a preferred display ratio")
  c=self.card(); self.st=tk.StringVar(value=self.d["stretch"])
  for v in ["Off","4:3","16:10","Custom"]:
   tk.Radiobutton(c,text=v,value=v,variable=self.st,bg=PANEL,fg=WHITE,selectcolor=RED,activebackground=PANEL).pack(anchor="w",padx=20,pady=5)
  row=tk.Frame(c,bg=PANEL); row.pack(anchor="w",padx=20,pady=12)
  self.w=tk.StringVar(value="1920"); self.h=tk.StringVar(value="1080")
  self.label(row,"Width",MUTED).pack(side="left"); tk.Entry(row,textvariable=self.w,width=8).pack(side="left",padx=6)
  self.label(row,"Height",MUTED).pack(side="left"); tk.Entry(row,textvariable=self.h,width=8).pack(side="left",padx=6)
  self.btn(c,"SAVE STRETCH",self.save_stretch).pack(anchor="w",padx=20,pady=12); self.note()
 def save_stretch(self):
  self.d["stretch"]=self.st.get()
  try: self.d["width"]=int(self.w.get()); self.d["height"]=int(self.h.get()); self.save()
  except ValueError: messagebox.showerror("ROB VISUALS","Width and height must be numbers.")
 def p_crosshair(self):
  self.head("Custom crosshair","Color, size, thickness, gap, center dot and live preview")
  wrap=tk.Frame(self.body,bg=BG); wrap.pack(fill="both",expand=True,padx=28)
  left=tk.Frame(wrap,bg=PANEL); left.pack(side="left",fill="y",padx=(0,12))
  right=tk.Frame(wrap,bg=PANEL); right.pack(side="left",fill="both",expand=True)
  self.cv=tk.Canvas(right,bg="#252525",highlightthickness=0); self.cv.pack(fill="both",expand=True,padx=12,pady=12)
  self.btn(left,"CHOOSE COLOR",self.color,False).pack(padx=14,pady=12)
  for name,key,lo,hi in [("Size","crosshair_size",4,50),("Thickness","crosshair_thickness",1,8),("Gap","crosshair_gap",0,25)]:
   tk.Label(left,text=name.upper(),bg=PANEL,fg=MUTED).pack(anchor="w",padx=14)
   v=tk.IntVar(value=self.d[key]); tk.Scale(left,from_=lo,to=hi,orient="horizontal",variable=v,bg=PANEL,fg=WHITE,troughcolor="#444",highlightthickness=0,command=lambda x,k=key:self.update_cross(k,int(float(x)))).pack(padx=8)
  self.dot=tk.BooleanVar(value=self.d["crosshair_dot"]); tk.Checkbutton(left,text="Center dot",variable=self.dot,command=self.draw,bg=PANEL,fg=WHITE,selectcolor=RED,activebackground=PANEL).pack(anchor="w",padx=14,pady=10)
  self.draw(); self.note("Crosshair is previewed in the launcher only; an in-game overlay is not included.")
 def update_cross(self,k,v): self.d[k]=v; self.draw()
 def color(self):
  x=colorchooser.askcolor(color=self.d["crosshair_color"])
  if x and x[1]: self.d["crosshair_color"]=x[1]; self.draw()
 def draw(self):
  if not hasattr(self,"cv"): return
  self.d["crosshair_dot"]=self.dot.get() if hasattr(self,"dot") else self.d["crosshair_dot"]
  c=self.cv; c.delete("all"); c.update_idletasks(); x=max(200,c.winfo_width()//2); y=max(150,c.winfo_height()//2)
  s=self.d["crosshair_size"]; g=self.d["crosshair_gap"]; t=self.d["crosshair_thickness"]; col=self.d["crosshair_color"]
  c.create_line(x-s,y,x-g,y,fill=col,width=t); c.create_line(x+g,y,x+s,y,fill=col,width=t); c.create_line(x,y-s,x,y-g,fill=col,width=t); c.create_line(x,y+g,x,y+s,fill=col,width=t)
  if self.d["crosshair_dot"]: c.create_oval(x-2,y-2,x+2,y+2,fill=col,outline=col)
 def p_weapon(self): self.skins("Weapon")
 def p_character(self): self.skins("Character")
 def skins(self,kind):
  self.head(kind+" skins","Concept catalogue; designs are not applied to the game")
  grid=tk.Frame(self.body,bg=BG); grid.pack(fill="x",padx=24)
  for n,col,desc in [("Crimson","#a51e2d","Red combat theme"),("Shadow","#343434","Graphite concept"),("Neon","#18a66a","Green neon"),("Frost","#5d9bc5","Ice blue"),("Violet","#8156b5","Purple energy"),("Gold","#b58a2c","Gold accents")]:
   c=tk.Frame(grid,bg=PANEL); c.pack(side="left",fill="both",expand=True,padx=4,pady=6)
   tk.Canvas(c,width=95,height=65,bg=col,highlightthickness=0).pack(padx=8,pady=10)
   self.label(c,n.upper(),WHITE,9,True).pack(); self.label(c,desc,MUTED,8).pack(pady=4)
   self.btn(c,"SELECT",lambda x=n:self.setv("skin",x,kind+" Skins"),False).pack(padx=8,pady=8)
  self.note()
 def p_skin_creator(self):
  self.head("Skin creator","Create a named color concept")
  c=self.card(); self.skinname=tk.StringVar(value="My Custom Skin"); tk.Entry(c,textvariable=self.skinname,width=35).pack(anchor="w",padx=20,pady=15)
  self.skincol="#e32636"; self.sw=tk.Label(c,text="       ",bg=self.skincol); self.sw.pack(anchor="w",padx=20)
  self.btn(c,"CHOOSE COLOR",self.skincolor,False).pack(anchor="w",padx=20,pady=10)
  self.btn(c,"SAVE SKIN CONCEPT",self.save_skin).pack(anchor="w",padx=20,pady=15); self.note()
 def skincolor(self):
  x=colorchooser.askcolor(color=self.skincol)
  if x and x[1]: self.skincol=x[1]; self.sw.configure(bg=x[1])
 def save_skin(self): self.d["custom_skin_name"]=self.skinname.get(); self.d["custom_skin_color"]=self.skincol; self.save()
 def p_profiles(self):
  self.head("Configs & profiles","Save locally, export or import JSON")
  c=self.card(); self.pn=tk.StringVar(value=self.d.get("profile_name","Default")); tk.Entry(c,textvariable=self.pn,width=35).pack(anchor="w",padx=20,pady=15)
  self.btn(c,"SAVE PROFILE",self.save_named).pack(anchor="w",padx=20,pady=7)
  self.btn(c,"EXPORT JSON",self.export,False).pack(anchor="w",padx=20,pady=7)
  self.btn(c,"IMPORT JSON",self.import_,False).pack(anchor="w",padx=20,pady=7); self.note()
 def save_named(self): self.d["profile_name"]=self.pn.get(); self.save()
 def export(self):
  f=filedialog.asksaveasfilename(defaultextension=".json",filetypes=[("JSON","*.json")])
  if f: Path(f).write_text(json.dumps(self.d,indent=2),encoding="utf-8")
 def import_(self):
  f=filedialog.askopenfilename(filetypes=[("JSON","*.json")])
  if f:
   try: self.d.update(json.loads(Path(f).read_text(encoding="utf-8"))); self.save(True); messagebox.showinfo("ROB VISUALS","Profile imported.")
   except Exception as e: messagebox.showerror("Import failed",str(e))
 def p_marketplace(self):
  self.head("Config marketplace","Community sharing is not connected yet")
  c=self.card(); self.label(c,"COMING SOON",RED,15,True).pack(anchor="w",padx=20,pady=20)
  self.label(c,"No online accounts, database, uploads or downloads are connected in this beta.",MUTED,10).pack(anchor="w",padx=20,pady=10)
  self.btn(c,"OPEN WEBSITE",lambda:webbrowser.open(SITE),False).pack(anchor="w",padx=20,pady=20); self.note()
 def p_updates(self):
  self.head("Updates & info","ROB VISUALS beta")
  c=self.card(); self.label(c,"BETA 0.2 — VISUAL LAUNCHER",RED,14,True).pack(anchor="w",padx=20,pady=20)
  self.label(c,"Graphics presets • Stretch preferences • Crosshair designer • Weapon and character skin concepts • Skin creator • Profile import/export • Marketplace placeholder",WHITE,10,wraplength=750,justify="left").pack(anchor="w",padx=20,pady=10)
  self.btn(c,"OPEN PROJECT WEBSITE",lambda:webbrowser.open(SITE),False).pack(anchor="w",padx=20,pady=20); self.note()
 def setv(self,k,v,p): self.d[k]=v; self.save(True); self.page(p)

if __name__=="__main__": App().mainloop()

