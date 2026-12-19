(() => {
  const canvas = document.getElementById("scene");
  const ctx = canvas.getContext("2d", { alpha: true });
  const pauseButton = document.getElementById("pauseButton");
  const wishButton = document.getElementById("sparkleButton");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let width = 0, height = 0, dpr = 1, time = 0, paused = reduceMotion;
  let last = 0, wishes = [];
  const palette = ["#ff79b7", "#c78aff", "#f6b4dc", "#91aaff", "#ffd09b", "#e5a8ff"];
  const rand = (a, b) => a + Math.random() * (b - a);
  const flowers = [];
  const dust = [];
  const butterflies = [];

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = window.innerWidth; height = window.innerHeight;
    canvas.width = Math.floor(width * dpr); canvas.height = Math.floor(height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    createFlowers();
    createDust();
  }

  function createFlowers() {
    flowers.length = 0;
    const cx = width * (width < 700 ? .62 : .69);
    const cy = height * (width < 700 ? .69 : .59);
    const scale = Math.min(width / 950, height / 700, 1.05);
    const specs = [
      [-135, 20, 72, 0, 11], [-65, -78, 88, 1, 12], [35, -112, 83, 2, 11],
      [135, -32, 78, 3, 10], [42, 75, 65, 4, 10], [-205, -82, 51, 3, 9],
      [220, -120, 53, 0, 9]
    ];
    specs.forEach(([x,y,r,c,n], i) => flowers.push({
      x: cx + x*scale, y: cy + y*scale, r: r*scale,
      color: palette[c], petals: n, phase: i*1.7
    }));
    butterflies.length = 0;
    butterflies.push(
      {x: cx-230*scale, y: cy-180*scale, radius: 70*scale, phase: .4, color: "#ffc2e1"},
      {x: cx+220*scale, y: cy-230*scale, radius: 82*scale, phase: 2.5, color: "#c9b0ff"},
      {x: cx+190*scale, y: cy+35*scale, radius: 55*scale, phase: 4.1, color: "#ffd4a3"}
    );
  }

  function createDust() {
    dust.length = 0;
    for (let i=0; i<170; i++) dust.push({
      x: rand(0,width), y: rand(0,height), r: rand(.6,2.1),
      speed: rand(7,27), phase: rand(0,Math.PI*2), gold: Math.random() > .35
    });
  }

  function glowCircle(x,y,r,color,alpha=1) {
    const g = ctx.createRadialGradient(x,y,0,x,y,r);
    g.addColorStop(0, color.replace("ALPHA", alpha));
    g.addColorStop(1, color.replace("ALPHA", 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x,y,r,0,Math.PI*2); ctx.fill();
  }

  function drawStem(f, i) {
    const baseX = width * (width < 700 ? .62 : .69) + (i-3)*9;
    const baseY = height * .94;
    ctx.beginPath(); ctx.moveTo(f.x, f.y+f.r*.16);
    ctx.quadraticCurveTo(f.x+(baseX-f.x)*.35, f.y+f.r*.9, baseX, baseY);
    ctx.strokeStyle = "rgba(75,155,112,.62)"; ctx.lineWidth = 3; ctx.stroke();
    const lx = f.x+(baseX-f.x)*.55, ly = f.y+(baseY-f.y)*.55;
    ctx.save(); ctx.translate(lx,ly); ctx.rotate((i%2 ? -.55 : .55));
    ctx.fillStyle = "rgba(72,160,116,.72)";
    ctx.beginPath(); ctx.ellipse(0,0,17,6,0,0,Math.PI*2); ctx.fill(); ctx.restore();
  }

  function drawFlower(f, t) {
    const pulse = 1 + .025*Math.sin(t*1.8+f.phase), r = f.r*pulse;
    glowCircle(f.x,f.y,r*1.25,"rgba(210,110,255,ALPHA)",.18);
    for (let layer=0; layer<3; layer++) {
      const count=f.petals, spread=r*(.40-layer*.065), len=r*(.37-layer*.075);
      for(let i=0;i<count;i++) {
        const a=i*Math.PI*2/count + f.phase*.12 + t*.018;
        const x=f.x+Math.cos(a)*spread, y=f.y+Math.sin(a)*spread;
        ctx.save(); ctx.translate(x,y); ctx.rotate(a);
        ctx.shadowColor=f.color; ctx.shadowBlur=18-layer*4;
        ctx.globalAlpha=.48+layer*.17;
        const grad=ctx.createLinearGradient(-len*.6,0,len*.7,0);
        grad.addColorStop(0,"rgba(255,255,255,.08)"); grad.addColorStop(.5,f.color); grad.addColorStop(1,"rgba(255,255,255,.65)");
        ctx.fillStyle=grad; ctx.beginPath(); ctx.ellipse(0,0,len,r*(.105+layer*.012),0,0,Math.PI*2); ctx.fill();
        ctx.restore();
      }
    }
    ctx.globalAlpha=1; ctx.shadowColor="#ffe0ad"; ctx.shadowBlur=22;
    ctx.fillStyle="#ffe3b2"; ctx.beginPath(); ctx.arc(f.x,f.y,r*.105,0,Math.PI*2); ctx.fill();
    ctx.shadowBlur=0; ctx.fillStyle="#fff8e9"; ctx.beginPath(); ctx.arc(f.x-r*.025,f.y-r*.025,r*.035,0,Math.PI*2); ctx.fill();
  }

  function drawButterfly(b,t) {
    const a=t*.58+b.phase, x=b.x+Math.cos(a)*b.radius, y=b.y+Math.sin(a*1.3)*b.radius*.52;
    const flap=5+Math.abs(Math.sin(t*8+b.phase))*8;
    ctx.save(); ctx.translate(x,y); ctx.shadowColor=b.color; ctx.shadowBlur=16;
    ctx.fillStyle=b.color; ctx.globalAlpha=.82;
    ctx.beginPath(); ctx.ellipse(-flap*.55,-2,flap,6,-.35,0,Math.PI*2); ctx.fill();
    ctx.beginPath(); ctx.ellipse(flap*.55,-2,flap,6,.35,0,Math.PI*2); ctx.fill();
    ctx.globalAlpha=1; ctx.strokeStyle="#fff0db"; ctx.lineWidth=1.5;
    ctx.beginPath(); ctx.moveTo(0,-5); ctx.lineTo(0,6); ctx.stroke();
    ctx.restore();
  }

  function draw(t, dt) {
    ctx.clearRect(0,0,width,height);
    const bg=ctx.createRadialGradient(width*.68,height*.55,5,width*.68,height*.55,Math.max(width,height)*.78);
    bg.addColorStop(0,"rgba(80,35,112,.28)"); bg.addColorStop(.55,"rgba(29,13,53,.12)"); bg.addColorStop(1,"rgba(4,2,14,.05)");
    ctx.fillStyle=bg; ctx.fillRect(0,0,width,height);

    flowers.forEach((f,i)=>drawStem(f,i));
    flowers.forEach(f=>drawFlower(f,t));

    dust.forEach(p=>{
      p.y-=p.speed*dt; p.x+=Math.sin(t*.7+p.phase)*7*dt;
      if(p.y<-5){p.y=height+5;p.x=rand(0,width);}
      const pulse=.25+.75*(.5+.5*Math.sin(t*2.7+p.phase));
      ctx.globalAlpha=pulse*.85; ctx.fillStyle=p.gold?"#ffd39a":"#c7b3ff";
      ctx.shadowColor=ctx.fillStyle; ctx.shadowBlur=p.r*5;
      ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,Math.PI*2); ctx.fill();
      if(pulse>.9 && p.r>1.3){ctx.fillRect(p.x-4,p.y-.5,8,1);ctx.fillRect(p.x-.5,p.y-4,1,8);}
    });
    ctx.globalAlpha=1; ctx.shadowBlur=0;
    butterflies.forEach(b=>drawButterfly(b,t));

    wishes=wishes.filter(w=>t-w.born<w.life);
    wishes.forEach(w=>{
      const age=t-w.born, alpha=1-age/w.life;
      ctx.globalAlpha=alpha; ctx.strokeStyle="#ffe1ad"; ctx.lineWidth=1.5;
      ctx.shadowColor="#ffd09b"; ctx.shadowBlur=18;
      ctx.beginPath(); ctx.arc(w.x,w.y,age*22,0,Math.PI*2); ctx.stroke();
      ctx.font="22px Georgia"; ctx.fillStyle="#ffe1ad"; ctx.fillText("✧",w.x-7,w.y+7);
    });
    ctx.globalAlpha=1; ctx.shadowBlur=0;
  }

  function frame(now) {
    const dt=Math.min((now-last)/1000 || 0, .04); last=now;
    if(!paused) time+=dt;
    draw(time, paused ? 0 : dt);
    requestAnimationFrame(frame);
  }

  pauseButton.addEventListener("click",()=>{
    paused=!paused;
    pauseButton.innerHTML=paused?'<span class="button-icon">▶</span> Resume animation':'<span class="button-icon">Ⅱ</span> Pause animation';
  });
  wishButton.addEventListener("click",()=>{
    wishes.push({x:rand(width*.45,width*.85),y:rand(height*.25,height*.75),born:time,life:2.2});
  });
  window.addEventListener("resize",resize);
  resize();
  requestAnimationFrame(frame);
})();