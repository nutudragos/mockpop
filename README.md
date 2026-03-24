# mockpop

A simple CLI tool that generates CSV files with mock data. Define your column headers and a template string with wildcards — mockpop fills in random values for every row.

No dependencies. Requires Python 3.6+.

---

## Usage

```
python3 mockpop.py -h HEADERS -r ROWS -b BODY [-w WORDLIST] [-o OUTPUT]
```

## Arguments

| Flag              | Description                                                    |
|-------------------|----------------------------------------------------------------|
| `-h`, `--header`  | Comma-separated column names for the header row *(required)*  |
| `-r`, `--rows`    | Number of data rows to generate *(required)*                  |
| `-b`, `--body`    | Comma-separated column templates with wildcards *(required)*  |
| `-w`, `--wordlist`| Path to a plain text wordlist file, one word per line         |
| `-o`, `--output`  | Output file path. Prints to stdout if omitted                 |
| `--help`          | Show help and exit                                            |

The number of comma-separated values in `-h` and `-b` must match.

---

## Wildcards

Use these placeholders in your `-b` template. Replace `N` with any positive integer.

| Wildcard   | Output                                          | Example         |
|------------|-------------------------------------------------|-----------------|
| `<rndN>`   | N random alphanumeric characters (`a-z`, `0-9`)| `<rnd6>` → `k3m9xq` |
| `<numN>`   | N random digit characters (`0-9`)              | `<num4>` → `0472` |
| `<ltrN>`   | N random letter characters (`a-z`)             | `<ltr5>` → `xwtbp` |
| `<word>`   | A random word from the wordlist (`-w` required)| `<word>` → `Alice` |
| `<<`       | Literal `<`                                     | `<<rnd3>>` → `<rnd3>` |
| `>>`       | Literal `>`                                     |                 |

---

## Examples

### Basic: alphanumeric and numeric wildcards

```bash
python3 mockpop.py -h id,code -b "<rnd8>,<num4>" -r 4
```

```
id,code
a3kx92mb,7284
q0wz5rje,0193
b8cv14ys,5561
n2pl73du,8047
```

---

### Using a wordlist

Given a `names.txt` containing one name per line:

```bash
python3 mockpop.py -h username,score -b "<word><num3>,<num2>" -w names.txt -r 3
```

```
username,score
Alice042,87
Bob719,14
Ed205,63
```

---

### Mixed static text and wildcards

```bash
python3 mockpop.py -h ref,label -b "REF-<num5>,item_<ltr4>" -r 3
```

```
ref,label
REF-08273,item_xwbt
REF-51904,item_pqkm
REF-37612,item_cfvn
```

---

### Write to a file

```bash
python3 mockpop.py -h col1,col2,col3 -b "<rnd4>,<num3>,<ltr6>" -r 100 -o data.csv
```

---

### Escaping angle brackets

Use `<<` and `>>` to include literal `<` and `>` in output:

```bash
python3 mockpop.py -h tag,value -b "<<b>>,<rnd5>" -r 2
```

```
tag,value
<b>,x3km9
<b>,q7wz2
```

---

## Wordlist format

A plain text file with one word per line. Blank lines are ignored.

```
Alice
Bob
Carol
Dave
Ed
```
