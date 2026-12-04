def sketch(kind):
    FC=10; QS=[1.2+i*0.2 for i in range(40)]
    avc=lambda q:2-0.4*q+0.06*q*q; mc=lambda q:2-0.8*q+0.18*q*q
    S=[]
    if kind=='a':
        S.append(('AFC1',[(q,FC/q) for q in QS],False))
        S.append(('AFC2',[(q,16/q) for q in QS],True))
        S.append(('ATC1',[(q,FC/q+avc(q)) for q in QS],False))
        S.append(('ATC2',[(q,16/q+avc(q)) for q in QS],True))
        S.append(('AVC',[(q,avc(q)) for q in QS],False))
        S.append(('MC',[(q,mc(q)) for q in QS],False))
    else:
        S.append(('AFC',[(q,FC/q) for q in QS],False))
        for n,f in (('ATC',lambda q:FC/q+avc(q)),('AVC',avc),('MC',mc)):
            S.append((n+'1',[(q,f(q)) for q in QS],False))
            S.append((n+'2',[(q,f(q)+1) for q in QS],True))
    return dict(xmax=9.8,ymax=9,xl='Q',yl='Costs',series=S,xt=[],yt=[])
DOC=[
('titleL','Homework Ch. 13 - The Costs of Production'),
('h1','Part 1'),
('ans','1. c ($300). Total cost = explicit cost + implicit cost. Explicit: $100 of seeds. Implicit: 10 hours × $20 of banjo lessons he gave up = $200. Total = 100 + 200 = $300.'),
('ans','2. a ($50; $10). Accounting profit = revenue - explicit costs = 60 - 10 = $50. Economic profit = revenue - explicit - implicit costs = 60 - 10 - 40 (the lawn-mowing income he gave up) = $10.'),
('ans','3. a (6 bushels). Marginal product of the 1st bag = 3, of the 2nd bag = 5 - 3 = 2. With diminishing marginal product, the 3rd bag must add less than 2, so output is less than 7. Only 6 bushels fits.'),
('ans','4. d. As output rises, each extra input adds less output, so the production function gets flatter. Each extra unit of output then needs more inputs, so the total-cost curve gets steeper.'),
('ans','5. d. MC = ΔTC/ΔQ = (5,008 - 5,000)/1 = $8. ATC = TC/Q = 5,000/1,000 = $5.'),
('ans','6. c. When MC (15) is below ATC (25), the extra unit pulls the average down, so ATC must decrease. Nothing tells us what happens to MC.'),
('ans','7. b. A $1,000 license fee does not depend on output, so it is a fixed cost. Only AFC and ATC shift up; AVC and MC are unchanged.'),
('ans','8. a. Specialization makes workers more productive at higher output, so the firm has economies of scale and falling long-run ATC.'),
('ans','9. d. ATC at 9 jets = 9/9 = $1 million; ATC at 10 jets = 11/10 = $1.1 million. Long-run ATC rises with output, so there are diseconomies of scale.'),
('h1','Part 2'),
('h2',"Problem 2 - Buffy's amulet store"),
('ans','a. Opportunity cost is whatever must be given up to get an item: the value of the best alternative forgone.'),
('ans','b. Opportunity cost of running the store for a year = explicit costs + forgone salary = $350,000 + $80,000 = $430,000.'),
('ans','c. An accountant counts only explicit costs: accounting profit = $400,000 - $350,000 = $50,000.'),
('ans','d. Economic profit = $400,000 - $430,000 = -$30,000. The store earns less than Buffy would get by staying in her job, so she should not open it.'),
('ans','e. She earns positive economic profit only if revenue exceeds total opportunity cost: revenue > $430,000.'),
('h2','Problem 3'),
('ans','a. Marginal product = extra fish from one more hour (MP = ΔQ/Δhours).'),
('table',[['Hours','Fish (lb)','MP (lb)','Total cost ($)'],['0','0','-','10'],['1','10','10','15'],['2','18','8','20'],['3','24','6','25'],['4','28','4','30'],['5','30','2','35']]),
('ans','b. Production function:'),
('plot',dict(xmax=5.4,ymax=34,xl='hours',yl='fish (lb)',series=[('',[(0,0),(1,10),(2,18),(3,24),(4,28),(5,30)],False)],xt=[1,2,3,4,5],yt=[10,20,30],dots=True)),
('p','The curve rises but gets flatter: each extra hour adds less fish than the one before. This is diminishing marginal product (e.g. the best fishing spots get used up, or the fisherman gets tired).'),
('ans','c. Total cost = $10 fixed cost + $5 × hours. Total-cost curve (quantity of fish on the horizontal axis):'),
('plot',dict(xmax=33,ymax=38,xl='fish (lb)',yl='TC ($)',series=[('',[(0,10),(10,15),(18,20),(24,25),(28,30),(30,35)],False)],xt=[10,20,30],yt=[10,20,30],dots=True)),
('p','The curve starts at $10 (fixed cost at zero output) and gets steeper as output rises. Because of diminishing marginal product, each additional pound of fish takes more hours, so it costs more: the total-cost curve is the mirror image of the flattening production function.'),
('h2','Problem 4 - Nimbus, Inc.'),
('p','Formulas: MP = ΔOutput/ΔWorkers; TC = $200 fixed + $100 × workers; ATC = TC/Q; MC = ΔTC/ΔQ.'),
('table',[['Workers','Output','MP','TC ($)','ATC ($)','MC ($)'],['0','0','-','200','-','-'],['1','20','20','300','15.00','100/20 = 5.00'],['2','50','30','400','8.00','100/30 = 3.33'],['3','90','40','500','5.56','100/40 = 2.50'],['4','120','30','600','5.00','100/30 = 3.33'],['5','140','20','700','5.00','100/20 = 5.00'],['6','150','10','800','5.33','100/10 = 10.00'],['7','155','5','900','5.81','100/5 = 20.00']]),
('ans','a. Marginal product first rises (20, 30, 40) and then falls (30, 20, 10, 5). The first workers gain from specialization and teamwork; after that, extra workers share the same fixed equipment, so diminishing marginal product sets in.'),
('ans','b. See the Total cost column: TC = 200 + 100 × workers.'),
('ans','c. Average total cost first falls (15 → 5) and then rises (5 → 5.81): the ATC curve is U-shaped. At low output, fixed cost is spread over more units; at high output, diminishing marginal product raises costs.'),
('ans','d. Marginal cost first falls (5 → 2.50) and then rises (2.50 → 20).'),
('ans','e. MC = wage / MP = $100 / MP, so the two columns move in opposite directions. When MP is rising, MC is falling; when MP falls (diminishing marginal product), MC rises.'),
('ans','f. When MC is below ATC, ATC falls (workers 1-4). When MC is above ATC, ATC rises (workers 6-7). MC crosses ATC at the minimum of ATC (≈ $5 at 120-140 brooms), the efficient scale.'),
('h2','Problem 5 - Gaming consoles'),
('p','First find total cost from ATC: TC = ATC × Q.'),
('ans','- TC at 600 consoles = 600 × $300 = $180,000'),
('ans','- TC at 601 consoles = 601 × $301 = $180,901'),
('ans','- Marginal cost of the 601st console = 180,901 - 180,000 = $901'),
('p','The caller offers $550, which is less than the $901 it costs to make one more console. Do not accept: the sale would cut profit by $901 - $550 = $351. The relevant comparison is price vs. marginal cost, not price vs. average cost.'),
('h2','Problem 6 - Pizzeria'),
('ans','a. Fixed cost = total cost when nothing is produced = $300.'),
('ans','b. MC = ΔTC/ΔQ, or equivalently ΔVC/ΔQ.'),
('table',[['Q (dozen)','TC ($)','VC ($)','MC from TC','MC from VC'],['0','300','0','-','-'],['1','350','50','50','50'],['2','390','90','40','40'],['3','420','120','30','30'],['4','450','150','30','30'],['5','490','190','40','40'],['6','540','240','50','50']]),
('p','The two sets of numbers are identical. TC = FC + VC and fixed cost does not change with output, so every change in total cost is a change in variable cost: ΔTC = ΔVC.'),
('h2',"Problem 7 - Vinnie's painting company"),
('p','Fixed cost = $200. AFC = FC/Q, AVC = VC/Q, ATC = AFC + AVC.'),
('table',[['Houses','VC ($)','AFC ($)','AVC ($)','ATC ($)'],['1','10','200.00','10.00','210.00'],['2','20','100.00','10.00','110.00'],['3','40','66.67','13.33','80.00'],['4','80','50.00','20.00','70.00'],['5','160','40.00','32.00','72.00'],['6','320','33.33','53.33','86.67'],['7','640','28.57','91.43','120.00']]),
('p','The efficient scale is the quantity that minimizes ATC: 4 houses per month (ATC = $70).'),
('h2','Problem 8 - Two tax proposals'),
('ans','a. Lump-sum tax of $300 per producer. The tax is paid no matter how many burgers are made, so it is a fixed cost. FC rises by $300.'),
('ans','- AFC shifts up: AFC = (FC + 300)/Q.'),
('ans','- ATC shifts up by the same amount, 300/Q. The shift is large at low output and small at high output.'),
('ans','- AVC and MC do not change: the tax does not change the cost of producing one more burger.'),
('plot',sketch('a')),
('ans','b. Tax of $1 per burger. The tax grows with every burger produced, so it is a variable cost. VC rises by $1 × Q.'),
('ans','- AVC shifts up by $1: AVC = (VC + 1 × Q)/Q = old AVC + 1.'),
('ans','- ATC shifts up by $1.'),
('ans','- MC shifts up by $1: each extra burger now costs $1 more.'),
('ans','- AFC does not change: fixed cost is unaffected.'),
('plot',sketch('b')),
('h2',"Problem 9 - Jane's Juice Bar"),
('ans','a. Fixed cost = TC at Q = 0 = $30. AVC = VC/Q, ATC = TC/Q, MC = ΔTC/ΔQ.'),
('table',[['Q (vats)','VC ($)','TC ($)','AVC ($)','ATC ($)','MC ($)'],['0','0','30','-','-','-'],['1','10','40','10.00','40.00','10'],['2','25','55','12.50','27.50','15'],['3','45','75','15.00','25.00','20'],['4','70','100','17.50','25.00','25'],['5','100','130','20.00','26.00','30'],['6','135','165','22.50','27.50','35']]),
('ans','b. Graph of the three curves:'),
('plot',dict(xmax=6.6,ymax=42,xl='Q (vats)',yl='$',series=[('ATC',[(1,40),(2,27.5),(3,25),(4,25),(5,26),(6,27.5)],False),('AVC',[(1,10),(2,12.5),(3,15),(4,17.5),(5,20),(6,22.5)],False),('MC',[(1,10),(2,15),(3,20),(4,25),(5,30),(6,35)],False)],xt=[1,2,3,4,5,6],yt=[10,20,30,40],dots=True)),
('p','MC and ATC: while MC is below ATC (Q = 1-3), ATC falls; once MC is above ATC (Q = 5-6), ATC rises. So the MC curve crosses the ATC curve at its minimum (ATC = MC = $25 at Q = 4, the efficient scale).'),
('p','MC and AVC: the same logic applies. MC equals AVC at Q = 1 ($10), the minimum of AVC; after that MC is above AVC, so AVC keeps rising.'),
('p','Why: an average is pulled toward the marginal value. If the next unit costs less than the average, the average falls; if it costs more, the average rises.'),
('h2','Problem 10 - Economies or diseconomies of scale'),
('p','To judge scale effects, compute long-run average total cost (LRATC = TC/Q) and see whether it falls or rises as output grows.'),
('table',[['Q','Firm A','Firm B','Firm C'],['1','60/1 = 60.00','11/1 = 11.00','21/1 = 21.00'],['2','70/2 = 35.00','24/2 = 12.00','34/2 = 17.00'],['3','80/3 = 26.67','39/3 = 13.00','49/3 = 16.33'],['4','90/4 = 22.50','56/4 = 14.00','66/4 = 16.50'],['5','100/5 = 20.00','75/5 = 15.00','85/5 = 17.00'],['6','110/6 = 18.33','96/6 = 16.00','106/6 = 17.67'],['7','120/7 = 17.14','119/7 = 17.00','129/7 = 18.43']]),
('ans','- Firm A: LRATC falls at every quantity → economies of scale.'),
('ans','- Firm B: LRATC rises at every quantity → diseconomies of scale.'),
('ans','- Firm C: LRATC falls from 1 to 3 units (economies of scale) and rises from 4 to 7 units (diseconomies of scale). Its efficient scale is 3 units.'),
('h1','Part 3. Workbook'),
('pairs',[(f'{i}. {a}',f'{i+10}. {b}') for i,(a,b) in enumerate(zip('cacadbacdd','cbabadaabc'),1)]),
]
