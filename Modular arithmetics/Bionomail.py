# Sure! Let's expand both equations using the **binomial expansion** under the assumption that the exponents $e_1$, $e_2$ are **small** (or more importantly, that the expressions inside are **small relative to** $N$) so that we can ignore higher-order terms modulo $N = pq$.

# This technique is used in **Coppersmith-style attacks** or algebraic manipulation of RSA-style equations with linear expressions in the base.

# ---

# We are given:

# * $c_1 = (2p + 3q)^{e_1} \mod N$
# * $c_2 = (5p + 7q)^{e_2} \mod N$

# Let’s define:

# * $x = 2p + 3q$
# * $y = 5p + 7q$

# Now expand $x^{e_1}$ and $y^{e_2}$ using binomial expansion:

# ---

# ### 🔷 Step 1: Binomial Expansion

# Let’s write a general binomial expansion:

# $$
# (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k
# $$

# So for:

# #### $x = 2p + 3q$,

# we expand:

# $$
# x^{e_1} = (2p + 3q)^{e_1} = \sum_{k=0}^{e_1} \binom{e_1}{k} (2p)^{e_1-k} (3q)^k
# $$

# #### $y = 5p + 7q$,

# we expand:

# $$
# y^{e_2} = (5p + 7q)^{e_2} = \sum_{k=0}^{e_2} \binom{e_2}{k} (5p)^{e_2-k} (7q)^k
# $$

# ---

# ### 🔷 Step 2: Modular Consideration

# Since $N = pq$, then:

# * $p \equiv 0 \mod p$
# * $q \equiv 0 \mod q$
# * $pq \equiv 0 \mod N$

# So **any term containing both $p$ and $q$** will be divisible by $N$, and hence:

# > We can **ignore cross terms** like $p^a q^b$ where $a > 0$ and $b > 0$, because they'll vanish modulo $N$.

# Thus, we focus only on the **pure** $p$-power terms and $q$-power terms.

# So:

# $$
# c_1 = A \cdot p^{e_1} + B \cdot q^{e_1} \mod N
# $$

# $$
# c_2 = C \cdot p^{e_2} + D \cdot q^{e_2} \mod N
# $$

# Where:

# * $A = (2)^{e_1}$
# * $B = (3)^{e_1}$
# * $C = (5)^{e_2}$
# * $D = (7)^{e_2}$

# ---

# ### 🔷 Step 3: Eliminate one variable

# Multiply the first equation by $C$ and the second by $A$:

# $$
# C \cdot c_1 = C A p^{e_1} + C B q^{e_1}
# $$

# $$
# A \cdot c_2 = A C p^{e_2} + A D q^{e_2}
# $$

# Now subtract:

# $$
# A c_2 - C c_1 = A D q^{e_2} - C B q^{e_1} \mod N
# $$

# Factor the RHS:

# $$
# A c_2 - C c_1 = q^{e_1} (A D q^{e_2 - e_1} - C B) \mod N
# $$

# Now:

# * If you assume $q^{e_1}$ is small, and you know everything else, then you can try to solve for $q$ using **Coppersmith's method** or a GCD trick:

#   $$
#   \gcd(A c_2 - C c_1, N) \rightarrow \text{reveals } q
#   $$

# ---

# ### 🔷 Step 4: Practical application

# Plug in:

# * $A = 2^{e_1}$
# * $B = 3^{e_1}$
# * $C = 5^{e_2}$
# * $D = 7^{e_2}$
# * $N$, $c_1$, $c_2$ — from the challenge

# Then compute:

# $$
# g = \gcd(A c_2 - C c_1, N)
# $$

# If $g \neq 1$ and $g \neq N$, you found a **non-trivial factor** of $N$: either $p$ or $q$.

import math

# Given values
N = 14905562257842714057932724129575002825405393502650869767115942606408600343380327866258982402447992564988466588305174271674657844352454543958847568190372446723549627752274442789184236490768272313187410077124234699854724907039770193680822495470532218905083459730998003622926152590597710213127952141056029516116785229504645179830037937222022291571738973603920664929150436463632305664687903244972880062028301085749434688159905768052041207513149370212313943117665914802379158613359049957688563885391972151218676545972118494969247440489763431359679770422939441710783575668679693678435669541781490217731619224470152467768073
e1 = 12886657667389660800780796462970504910193928992888518978200029826975978624718627799215564700096007849924866627154987365059524315097631111242449314835868137
e2 = 12110586673991788415780355139635579057920926864887110308343229256046868242179445444897790171351302575188607117081580121488253540215781625598048021161675697
c1 = 14010729418703228234352465883041270611113735889838753433295478495763409056136734155612156934673988344882629541204985909650433819205298939877837314145082403528055884752079219150739849992921393509593620449489882380176216648401057401569934043087087362272303101549800941212057354903559653373299153430753882035233354304783275982332995766778499425529570008008029401325668301144188970480975565215953953985078281395545902102245755862663621187438677596628109967066418993851632543137353041712721919291521767262678140115188735994447949166616101182806820741928292882642234238450207472914232596747755261325098225968268926580993051
c2 = 14386997138637978860748278986945098648507142864584111124202580365103793165811666987664851210230009375267398957979494066880296418013345006977654742303441030008490816239306394492168516278328851513359596253775965916326353050138738183351643338294802012193721879700283088378587949921991198231956871429805847767716137817313612304833733918657887480468724409753522369325138502059408241232155633806496752350562284794715321835226991147547651155287812485862794935695241612676255374480132722940682140395725089329445356434489384831036205387293760789976615210310436732813848937666608611803196199865435145094486231635966885932646519

# Compute the common exponent
e1e2 = e1 * e2

# Compute the expression
term1 = pow(c1, e2, N) * pow(5, e1e2, N) % N
term2 = pow(c2, e1, N) * pow(2, e1e2, N) % N

# Compute q as gcd
q = math.gcd((term1 - term2) % N, N)
p = N // q

(p, q)
# Output the factors
print(f"p: {p}")
print(f"q: {q}")
# This code will output the factors p and q of the RSA modulus N.
# If the output is not as expected, ensure that the values of N, e1, e2, c1, and c2 are correct.