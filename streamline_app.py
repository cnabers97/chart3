import React, { useMemo, useState, useEffect } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Slider } from "@/components/ui/slider";
import { Star, Search, ScanLine, Camera, User, Home, PlusCircle, UploadCloud, Filter, Compass } from "lucide-react";
import { Radar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer } from "recharts";

// --- Helpers ---
const uid = () => Math.random().toString(36).slice(2, 9);
const round1 = (n) => Math.round(n * 10) / 10;
const save = (k, v) => localStorage.setItem(k, JSON.stringify(v));
const load = (k, fallback) => {
  try { return JSON.parse(localStorage.getItem(k)) ?? fallback } catch { return fallback }
};

// --- Seed Data (example items) ---
const SEED_ITEMS = [
  {
    id: uid(),
    type: "cheese",
    name: "Manchego DOP Curado",
    maker: "Quesos Navarro",
    origin: "La Mancha, Spain",
    milk: "Sheep",
    age: "6-9 mo",
    image: "https://images.unsplash.com/photo-1546549039-49e7e2d9d3a0?q=80&w=1600&auto=format&fit=crop",
    tags: ["nutty", "buttery", "firm"],
    price: 14.99,
    ratings: [
      { stars: 4.5, notes: "Buttery, grassy. Great with quince.", profile: { salt: 6, sweet: 3, umami: 6, funk: 2, cream: 4, smoke: 0, tang: 3 } },
      { stars: 4.0, notes: "Balanced; lovely nuttiness.", profile: { salt: 5, sweet: 2, umami: 5, funk: 1, cream: 3, smoke: 0, tang: 4 } },
    ],
  },
  {
    id: uid(),
    type: "meat",
    name: "Prosciutto di Parma",
    maker: "Salumeria Rossi",
    origin: "Parma, Italy",
    cut: "Ham, dry-cured",
    image: "https://images.unsplash.com/photo-1552332386-f8dd00dc2f85?q=80&w=1600&auto=format&fit=crop",
    tags: ["silky", "savory", "sweet"],
    price: 18.5,
    ratings: [
      { stars: 4.7, notes: "Melt-in-mouth. Delicate sweetness.", profile: { salt: 5, sweet: 4, umami: 7, funk: 1, cream: 3, smoke: 0, tang: 1 } },
      { stars: 4.3, notes: "Great with melon.", profile: { salt: 6, sweet: 3, umami: 6, funk: 1, cream: 2, smoke: 0, tang: 1 } },
    ],
  },
  {
    id: uid(),
    type: "cheese",
    name: "Gorgonzola Piccante",
    maker: "Caseificio Valverde",
    origin: "Lombardy & Piedmont, Italy",
    milk: "Cow",
    age: "3-4 mo",
    image: "https://images.unsplash.com/photo-1518562923427-19e694fbd8e9?q=80&w=1600&auto=format&fit=crop",
    tags: ["blue", "piquant", "crumbly"],
    price: 12.0,
    ratings: [
      { stars: 4.2, notes: "Spicy blue, big umami.", profile: { salt: 7, sweet: 2, umami: 8, funk: 7, cream: 3, smoke: 0, tang: 5 } },
    ],
  },
];

const FLAVOR_KEYS = [
  { key: "salt", label: "Salt" },
  { key: "sweet", label: "Sweet" },
  { key: "umami", label: "Umami" },
  { key: "funk", label: "Funk" },
  { key: "cream", label: "Cream" },
  { key: "smoke", label: "Smoke" },
  { key: "tang", label: "Tang" },
];

// --- Star Rating Component ---
function Stars({ value = 0, size = 18, onChange }) {
  const stars = [1, 2, 3, 4, 5];
  return (
    <div className="flex items-center gap-1">
      {stars.map((s) => (
        <button
          key={s}
          className="p-0.5"
          onClick={() => onChange && onChange(s)}
          aria-label={`Set rating ${s}`}
        >
          <Star
            className={value >= s ? "fill-current" : ""}
            width={size}
            height={size}
          />
        </button>
      ))}
      <span className="ml-1 text-sm text-muted-foreground">{round1(value)}</span>
    </div>
  );
}

// --- Flavor Radar ---
function FlavorRadar({ profile = {} }) {
  const data = FLAVOR_KEYS.map(({ key, label }) => ({
    metric: label,
    value: profile?.[key] ?? 0,
  }));
  return (
    <div className="h-64 w-full">
      <ResponsiveContainer>
        <RadarChart data={data} outerRadius="80%">
          <PolarGrid />
          <PolarAngleAxis dataKey="metric" />
          <PolarRadiusAxis angle={30} domain={[0, 10]} />
          <Radar dataKey="value" stroke="#111" fill="#111" fillOpacity={0.2} />
        </RadarChart>
      </ResponsiveContainer>
    </div>
  );
}

// --- Item Card ---
function ItemCard({ item, onOpen }) {
  const avg = useMemo(() => {
    if (!item.ratings?.length) return 0;
    return item.ratings.reduce((a, r) => a + r.stars, 0) / item.ratings.length;
  }, [item]);

  return (
    <Card className="overflow-hidden hover:shadow-lg transition-all cursor-pointer" onClick={() => onOpen(item)}>
      <div className="aspect-[16/9] w-full bg-muted overflow-hidden">
        <img src={item.image} alt={item.name} className="w-full h-full object-cover" />
      </div>
      <CardHeader className="pb-2">
        <CardTitle className="flex items-center justify-between text-lg">
          <span>{item.name}</span>
          <Badge variant="secondary" className="capitalize">{item.type}</Badge>
        </CardTitle>
        <div className="text-sm text-muted-foreground">{item.maker} - {item.origin}</div>
      </CardHeader>
      <CardContent className="pt-0">
        <div className="flex items-center justify-between">
          <Stars value={avg} />
          <div className="text-sm">${item.price.toFixed(2)}/lb</div>
        </div>
        <div className="mt-2 flex flex-wrap gap-1">
          {item.tags?.map((t) => (<Badge key={t} variant="outline" className="rounded-full">{t}</Badge>))}
        </div>
      </CardContent>
    </Card>
  );
}

// --- Detail Drawer ---
function Detail({ item, onClose, onRate }) {
  const avg = useMemo(() => {
    if (!item?.ratings?.length) return 0;
    return item.ratings.reduce((a, r) => a + r.stars, 0) / item.ratings.length;
  }, [item]);

  if (!item) return null;
  return (
    <div className="fixed inset-0 bg-black/40 z-40 flex" onClick={onClose}>
      <div className="ml-auto h-full w-full sm:w-[520px] bg-background shadow-xl p-4 sm:p-6 overflow-y-auto" onClick={(e) => e.stopPropagation()}>
        <div className="flex items-center justify-between gap-2">
          <div>
            <h2 className="text-2xl font-semibold">{item.name}</h2>
            <p className="text-muted-foreground">{item.maker} - {item.origin}</p>
          </div>
          <Button variant="ghost" onClick={onClose}>Close</Button>
        </div>
        <div className="mt-3 aspect-[16/9] w-full overflow-hidden rounded-xl">
          <img src={item.image} alt={item.name} className="w-full h-full object-cover" />
        </div>
        <div className="mt-4 grid sm:grid-cols-2 gap-4">
          <Card>
            <CardHeader>
              <CardTitle className="text-base">Community Rating</CardTitle>
            </CardHeader>
            <CardContent>
              <Stars value={avg} size={22} />
              <p className="text-sm text-muted-foreground mt-2">{item.ratings?.length ?? 0} ratings</p>
              <div className="mt-3">
                <FlavorRadar profile={aggregateProfile(item.ratings)} />
              </div>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle className="text-base">Quick Facts</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2 text-sm">
              {item.milk && <Fact label="Milk" value={item.milk} />}
              {item.age && <Fact label="Age" value={item.age} />}
              {item.cut && <Fact label="Cut" value={item.cut} />}
              <Fact label="Price" value={`$${item.price.toFixed(2)}/lb`} />
              <Fact label="Style" value={item.tags?.slice(0, 3).join(", ")} />
            </CardContent>
          </Card>
        </div>

        <Card className="mt-4">
          <CardHeader>
            <CardTitle className="text-base">Recent Notes</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            {item.ratings?.slice().reverse().map((r, i) => (
              <div key={i} className="border rounded-xl p-3">
                <div className="flex items-center justify-between">
                  <Stars value={r.stars} />
                  <div className="text-xs text-muted-foreground">Flavor profile</div>
                </div>
                <div className="mt-2 text-sm">{r.notes}</div>
                <div className="mt-2">
                  <FlavorRadar profile={r.profile} />
                </div>
              </div>
            ))}
            {!item.ratings?.length && <p className="text-sm text-muted-foreground">No ratings yet. Be the first!</p>}
          </CardContent>
        </Card>

        <RateForm item={item} onRate={onRate} />
      </div>
    </div>
  );
}

function Fact({ label, value }) {
  return (
    <div className="flex items-center justify-between">
      <span className="text-muted-foreground">{label}</span>
      <span className="font-medium">{value}</span>
    </div>
  );
}

function aggregateProfile(ratings = []) {
  if (!ratings.length) return {};
  const sums = {};
  FLAVOR_KEYS.forEach(({ key }) => (sums[key] = 0));
  ratings.forEach((r) => FLAVOR_KEYS.forEach(({ key }) => (sums[key] += r.profile?.[key] ?? 0)));
  const avg = {};
  FLAVOR_KEYS.forEach(({ key }) => (avg[key] = Math.round((sums[key] / ratings.length) * 10) / 10));
  return avg;
}

// --- Rate Form ---
function RateForm({ item, onRate }) {
  const [stars, setStars] = useState(0);
  const [notes, setNotes] = useState("");
  const [profile, setProfile] = useState({ salt: 5, sweet: 3, umami: 5, funk: 2, cream: 4, smoke: 1, tang: 3 });

  const update = (k, v) => setProfile((p) => ({ ...p, [k]: v }));

  const submit = () => {
    if (!stars) return alert("Please add a star rating.");
    onRate(item.id, { stars, notes: notes.trim(), profile });
    setStars(0); setNotes("");
  };

  return (
    <Card className="mt-4">
      <CardHeader>
        <CardTitle className="text-base flex items-center gap-2"><PlusCircle className="w-4 h-4"/> Add Your Rating</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="flex items-center gap-3">
          <span className="text-sm">Your rating:</span>
          <Stars value={stars} onChange={setStars} size={22} />
        </div>
        <div className="grid sm:grid-cols-2 gap-4">
          {FLAVOR_KEYS.map(({ key, label }) => (
            <div key={key}>
              <div className="flex items-center justify-between text-sm">
                <span>{label}</span>
                <span className="text-muted-foreground">{profile[key]}</span>
              </div>
              <Slider value={[profile[key]]} min={0} max={10} step={1} onValueChange={(v) => update(key, v[0])} />
            </div>
          ))}
        </div>
        <Textarea value={notes} onChange={(e) => setNotes(e.target.value)} placeholder="Add tasting notes, pairings, where you got it…" />
        <div className="flex justify-end">
          <Button onClick={submit}>Submit Rating</Button>
        </div>
      </CardContent>
    </Card>
  );
}

// --- Upload/Scan Mock ---
function ScanMock({ onRecognize }) {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");

  useEffect(() => {
    if (!file) return;
    const url = URL.createObjectURL(file);
    setPreview(url);
    return () => URL.revokeObjectURL(url);
  }, [file]);

  const fakeRecognize = () => {
    // Stubbed recognition that yields one of the seed items
    const options = ["Manchego DOP Curado", "Prosciutto di Parma", "Gorgonzola Piccante"];
    const guess = options[Math.floor(Math.random() * options.length)];
    onRecognize(guess);
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base flex items-center gap-2"><Camera className="w-4 h-4"/> Scan a Label</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="flex items-center gap-2">
          <Input type="file" accept="image/*" onChange={(e) => setFile(e.target.files?.[0] ?? null)} />
          <Button variant="secondary" onClick={fakeRecognize} disabled={!file}><ScanLine className="w-4 h-4 mr-1"/>Recognize</Button>
        </div>
        {preview && (
          <div className="aspect-[16/9] w-full overflow-hidden rounded-xl">
            <img src={preview} alt="preview" className="w-full h-full object-cover" />
          </div>
        )}
        {!preview && (
          <p className="text-sm text-muted-foreground">Upload a label photo to simulate scanning. We'll suggest a matching product.</p>
        )}
      </CardContent>
    </Card>
  );
}

// --- Filters ---
function Filters({ filters, setFilters }) {
  return (
    <div className="flex flex-wrap items-center gap-2">
      <Select value={filters.type} onValueChange={(v) => setFilters((f) => ({ ...f, type: v }))}>
        <SelectTrigger className="w-[160px]"><SelectValue placeholder="Type" /></SelectTrigger>
        <SelectContent>
          <SelectItem value="all">All Types</SelectItem>
          <SelectItem value="cheese">Cheese</SelectItem>
          <SelectItem value="meat">Cured Meat</SelectItem>
        </SelectContent>
      </Select>
      <Select value={filters.sort} onValueChange={(v) => setFilters((f) => ({ ...f, sort: v }))}>
        <SelectTrigger className="w-[180px]"><SelectValue placeholder="Sort" /></SelectTrigger>
        <SelectContent>
          <SelectItem value="rating">Top Rated</SelectItem>
          <SelectItem value="price_low">Price: Low to High</SelectItem>
          <SelectItem value="price_high">Price: High to Low</SelectItem>
          <SelectItem value="name">Name A→Z</SelectItem>
        </SelectContent>
      </Select>
      <Button variant="outline" size="sm" onClick={() => setFilters({ type: "all", sort: "rating", q: "" })}><Filter className="w-4 h-4 mr-1"/>Reset</Button>
    </div>
  );
}

// --- App ---
export default function App() {
  const [items, setItems] = useState(() => load("char_items", SEED_ITEMS));
  const [tab, setTab] = useState("discover");
  const [detail, setDetail] = useState(null);
  const [filters, setFilters] = useState({ type: "all", sort: "rating", q: "" });

  useEffect(() => { save("char_items", items) }, [items]);

  const filtered = useMemo(() => {
    let out = [...items];
    if (filters.type !== "all") out = out.filter((i) => i.type === filters.type);
    if (filters.q) {
      const q = filters.q.toLowerCase();
      out = out.filter((i) =>
        [i.name, i.maker, i.origin, ...(i.tags ?? [])].join(" ").toLowerCase().includes(q)
      );
    }
    // compute avg rating for sort
    const avg = (i) => (i.ratings?.reduce((a, r) => a + r.stars, 0) / (i.ratings?.length || 1)) || 0;
    if (filters.sort === "rating") out.sort((a, b) => (avg(b) - avg(a)));
    if (filters.sort === "price_low") out.sort((a, b) => a.price - b.price);
    if (filters.sort === "price_high") out.sort((a, b) => b.price - a.price);
    if (filters.sort === "name") out.sort((a, b) => a.name.localeCompare(b.name));
    return out;
  }, [items, filters]);

  const rate = (id, rating) => {
    setItems((prev) => prev.map((i) => (i.id === id ? { ...i, ratings: [...(i.ratings || []), rating] } : i)));
    alert("Thanks for rating!");
  };

  const recognizeToDetail = (name) => {
    const match = items.find((i) => i.name === name);
    if (match) setDetail(match);
  };

  // Simple profile stats
  const allRatings = items.flatMap((i) => i.ratings?.map((r) => ({ ...r, item: i })) || []);
  const profileAvg = aggregateProfile(allRatings.map((r) => r));

  return (
    <div className="min-h-screen bg-gradient-to-b from-background to-muted/30">
      <header className="sticky top-0 z-30 backdrop-blur border-b bg-background/70">
        <div className="mx-auto max-w-5xl px-4 py-3 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-xl bg-black/90 text-white grid place-items-center">🧀</div>
            <div className="leading-tight">
              <div className="font-semibold text-lg">Graze</div>
              <div className="text-xs text-muted-foreground">charcuterie ratings & discovery</div>
            </div>
          </div>
          <div className="hidden sm:flex items-center gap-2">
            <div className="relative">
              <Search className="w-4 h-4 absolute left-2 top-2.5 text-muted-foreground" />
              <Input value={filters.q} onChange={(e) => setFilters((f) => ({ ...f, q: e.target.value }))} className="pl-8 w-[240px]" placeholder="Search cheeses, meats, makers…" />
            </div>
            <Filters filters={filters} setFilters={setFilters} />
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-5xl p-4 sm:p-6">
        <Tabs value={tab} onValueChange={setTab}>
          <TabsList className="grid grid-cols-5 w-full">
            <TabsTrigger value="discover" className="flex items-center gap-2"><Home className="w-4 h-4"/>Discover</TabsTrigger>
            <TabsTrigger value="scan" className="flex items-center gap-2"><ScanLine className="w-4 h-4"/>Scan</TabsTrigger>
            <TabsTrigger value="rate" className="flex items-center gap-2"><PlusCircle className="w-4 h-4"/>Rate</TabsTrigger>
            <TabsTrigger value="search" className="flex items-center gap-2"><Search className="w-4 h-4"/>Search</TabsTrigger>
            <TabsTrigger value="profile" className="flex items-center gap-2"><User className="w-4 h-4"/>Profile</TabsTrigger>
          </TabsList>

          {/* Discover */}
          <TabsContent value="discover" className="mt-4">
            <div className="sm:hidden mb-4">
              <div className="relative">
                <Search className="w-4 h-4 absolute left-2 top-2.5 text-muted-foreground" />
                <Input value={filters.q} onChange={(e) => setFilters((f) => ({ ...f, q: e.target.value }))} className="pl-8" placeholder="Search cheeses, meats, makers…" />
              </div>
              <div className="mt-3"><Filters filters={filters} setFilters={setFilters} /></div>
            </div>
            <h2 className="text-xl font-semibold flex items-center gap-2"><Compass className="w-5 h-5"/>Top Picks Near You</h2>
            <p className="text-sm text-muted-foreground mb-4">Trending charcuterie rated by the community.</p>
            <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {filtered.map((i) => <ItemCard key={i.id} item={i} onOpen={setDetail} />)}
            </div>
          </TabsContent>

          {/* Scan */}
          <TabsContent value="scan" className="mt-4">
            <ScanMock onRecognize={recognizeToDetail} />
            <div className="mt-4 text-sm text-muted-foreground">Tip: in production, this would use on-device OCR + similarity search to find the best match, like Vivino’s label scan.</div>
          </TabsContent>

          {/* Rate */}
          <TabsContent value="rate" className="mt-4">
            <Card>
              <CardHeader>
                <CardTitle className="text-base">Add a New Item</CardTitle>
              </CardHeader>
              <CardContent className="grid sm:grid-cols-2 gap-4">
                <NewItemForm onCreate={(newItem) => setItems((prev) => [newItem, ...prev])} />
              </CardContent>
            </Card>
          </TabsContent>

          {/* Search */}
          <TabsContent value="search" className="mt-4">
            <Card>
              <CardHeader>
                <CardTitle className="text-base">Search Library</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex flex-col sm:flex-row gap-2">
                  <div className="relative flex-1">
                    <Search className="w-4 h-4 absolute left-2 top-2.5 text-muted-foreground" />
                    <Input value={filters.q} onChange={(e) => setFilters((f) => ({ ...f, q: e.target.value }))} className="pl-8" placeholder="Search by name, maker, origin, tag…" />
                  </div>
                  <Filters filters={filters} setFilters={setFilters} />
                </div>
                <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4 mt-4">
                  {filtered.map((i) => <ItemCard key={i.id} item={i} onOpen={setDetail} />)}
                  {!filtered.length && (
                    <div className="text-sm text-muted-foreground">No results. Try different filters.</div>
                  )}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Profile */}
          <TabsContent value="profile" className="mt-4">
            <div className="grid lg:grid-cols-3 gap-4">
              <Card className="lg:col-span-2">
                <CardHeader>
                  <CardTitle className="text-base">Your Taste Profile</CardTitle>
                </CardHeader>
                <CardContent>
                  {allRatings.length ? (
                    <FlavorRadar profile={profileAvg} />
                  ) : (
                    <p className="text-sm text-muted-foreground">Rate a few items to unlock your personal flavor radar.</p>
                  )}
                </CardContent>
              </Card>
              <Card>
                <CardHeader>
                  <CardTitle className="text-base">Stats</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-sm">
                  <Fact label="Items Rated" value={allRatings.length} />
                  <Fact label="Favorites" value={items.filter(i => (i.ratings||[]).some(r => r.stars >= 4.5)).length} />
                  <Fact label="Most Loved" value={items.slice().sort((a,b)=> (b.ratings?.reduce((s,r)=>s+r.stars,0)/(b.ratings?.length||1))-(a.ratings?.reduce((s,r)=>s+r.stars,0)/(a.ratings?.length||1)))[0]?.name || "—"} />
                </CardContent>
              </Card>
            </div>
          </TabsContent>
        </Tabs>
      </main>

      {detail && (
        <Detail item={detail} onClose={() => setDetail(null)} onRate={(id, r) => { setDetail(null); rate(id, r); }} />
      )}

      <footer className="py-8 text-center text-xs text-muted-foreground">© {new Date().getFullYear()} Graze — built as a Vivino‑style charcuterie prototype.</footer>
    </div>
  );
}

function NewItemForm({ onCreate }) {
  const [type, setType] = useState("cheese");
  const [name, setName] = useState("");
  const [maker, setMaker] = useState("");
  const [origin, setOrigin] = useState("");
  const [image, setImage] = useState("");
  const [price, setPrice] = useState(0);
  const [milk, setMilk] = useState("");
  const [age, setAge] = useState("");
  const [cut, setCut] = useState("");

  const create = () => {
    if (!name.trim()) return alert("Please add a name.");
    const base = { id: uid(), type, name: name.trim(), maker: maker.trim(), origin: origin.trim(), image: image.trim() || placeholderImage(type), price: Number(price)||0, tags: [], ratings: [] };
    if (type === "cheese") Object.assign(base, { milk: milk.trim(), age: age.trim() });
    if (type === "meat") Object.assign(base, { cut: cut.trim() });
    onCreate(base);
    setName(""); setMaker(""); setOrigin(""); setImage(""); setPrice(0); setMilk(""); setAge(""); setCut("");
    alert("Item added. Now open it to rate!");
  };

  return (
    <div className="space-y-3">
      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className="text-xs text-muted-foreground">Type</label>
          <Select value={type} onValueChange={setType}>
            <SelectTrigger className="w-full"><SelectValue /></SelectTrigger>
            <SelectContent>
              <SelectItem value="cheese">Cheese</SelectItem>
              <SelectItem value="meat">Cured Meat</SelectItem>
            </SelectContent>
          </Select>
        </div>
        <div>
          <label className="text-xs text-muted-foreground">Price (per lb)</label>
          <Input type="number" value={price} onChange={(e) => setPrice(e.target.value)} />
        </div>
      </div>
      <div className="grid sm:grid-cols-2 gap-3">
        <div>
          <label className="text-xs text-muted-foreground">Name</label>
          <Input value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g., Comté Réserve" />
        </div>
        <div>
          <label className="text-xs text-muted-foreground">Maker</label>
          <Input value={maker} onChange={(e) => setMaker(e.target.value)} placeholder="e.g., Fort des Rousses" />
        </div>
      </div>
      <div className="grid sm:grid-cols-2 gap-3">
        <div>
          <label className="text-xs text-muted-foreground">Origin</label>
          <Input value={origin} onChange={(e) => setOrigin(e.target.value)} placeholder="City/Region, Country" />
        </div>
        <div>
          <label className="text-xs text-muted-foreground">Image URL</label>
          <div className="flex gap-2">
            <Input value={image} onChange={(e) => setImage(e.target.value)} placeholder="https://…" />
            <Button type="button" variant="outline" onClick={() => setImage(placeholderImage(type))}><UploadCloud className="w-4 h-4 mr-1"/>Use Placeholder</Button>
          </div>
        </div>
      </div>

      {type === "cheese" ? (
        <div className="grid sm:grid-cols-2 gap-3">
          <div>
            <label className="text-xs text-muted-foreground">Milk</label>
            <Input value={milk} onChange={(e) => setMilk(e.target.value)} placeholder="Cow, Sheep, Goat, Buffalo…" />
          </div>
          <div>
            <label className="text-xs text-muted-foreground">Age</label>
            <Input value={age} onChange={(e) => setAge(e.target.value)} placeholder="e.g., 12 months" />
          </div>
        </div>
      ) : (
        <div>
          <label className="text-xs text-muted-foreground">Cut / Style</label>
          <Input value={cut} onChange={(e) => setCut(e.target.value)} placeholder="e.g., Coppa, Bresaola, Soppressata" />
        </div>
      )}

      <div className="flex justify-end">
        <Button onClick={create}>Add Item</Button>
      </div>
    </div>
  );
}

function placeholderImage(type) {
  return type === "cheese"
    ? "https://images.unsplash.com/photo-1519681393784-d120267933ba?q=80&w=1600&auto=format&fit=crop"
    : "https://images.unsplash.com/photo-1544025162-d76694265947?q=80&w=1600&auto=format&fit=crop";
}
