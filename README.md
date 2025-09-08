# Database NOSQL

These types fo databases are optimized specifically for applications that need large data volumes, flexible data models, and low latency. To achieve these objectives, NoSQL databases employ various techniques, and it's important to note that not all database options prioritize the same set of factors that are menitoned here:
- Consistency
- Atomocity, Consistency, Isolation, and Durability (ACID) transactions
- Query language and data access richness (simplified Create, Read, Update, Delete (CRUD))
- Sharding/partitioning of data sets on primary identifier keys
- Shifting the bruden of data and schema validations to the application

### 1. Key-value 
A key-value data store is a type of database that stores data as a collection of key-value pairs. In this type of data store, each data item is identified by a unique key, and the value associated with that key can be anything, such as string, number, objetc, or even another data structure.

| **Primary Key** | | **Products (Attributes)** |
| :--- | :--- | :--- |
| **Partition Key** | **Sort Key** | |
| `Product ID` | `Type` | |
| 1 | `Book ID` | Odyssey, Homer, 1871 |
| 2 | `Album ID` | 6 Partitas, Bach |
| 2 | `Album ID: Track ID` | Partita No. 1 |
| 3 | `Movie ID` | The Kid, Drama, Comedy, Chaplin |

### 2. Document 
In a document database, the data is stored in documents, Each document is tipically a nested structure of keys and values. The values can be atomic data types, or complex elements such as lists, arrays, nested objects, or child collections (for example, a collection in the document database is analogous to a table in relational database, except there is no single schema enforced upon all documents). 

Documents are retrieved by unique keys. It may also be possible to retrieve only parts of a document, for example, the cost of an item to run queries suach as aggregation, querying using examples based on a text string, ro even full-text search. Most document databases also allow you to define secondary indexes.

You can transfer the application code object model directly into a document using several different formats. The most commonly used are JavaScript Object Notation (JSON), Binary JavaScript Object Notation (BSON), and Extensible Markup Language (XML)

| **Key** | **Document** |
| :--- | :--- |
| 101 | `{ "ID": "1001", "ItemsOrdered":[ { "ItemID": "1", "Quantity": "2", "Cost": "1000" }, { "ItemID": "1001", "Quantity": "2", "Cost": "1000" } ], "OrderDate": "05/11/2019" }` |
| 102 | `{ "ID": "1002", "ItemsOrdered":[ { "ItemID": "2890", "Quantity": "11", "Cost": "10000" } ], "OrderDate": "05/11/2019" }` |


### 3. Wide-column
A wide column data store is a type of NoSQL database that store data in columns rather than rows, making it highly scalable and flexible. In a while column data store, data is organized into column families, which are groups of columns that share the same attirbutes. 

Each row in wide column data store is identified by a unique row key, and the columns in that row are further divided into column names and values.

Unlike traditional relational databases, which have a fixed number of columns and data types, wide column data stores allow for a variable number of columns and support multiple data types. THe most significant  benefit of having column-oriented databases is that you can store large amounts of data within a sigle column. 

### **ColumnFamily: UserProfile**

| **Row Key** | **Column1** | **Column2** | **Column3** |
| :--- | :--- | :--- | :--- |
| **ID: 101** | **Name**<br>First Name: John<br>Last Name: Doe | **ContactInfo**<br>Email: email1@ex.com<br>Phone#: 4084006666 | **Age**<br>40 |
| **ID: 102** | **Name**<br>First Name: John<br>Last Name: Doe<br>Title: Dr. | **ContactInfo**<br>Email: email1@ex.com | **Country**<br>US |

### 4. Graph 
Graph databases are used to stores and query highly connected data. Data can be modeled in the form of entities (also referred to as nodes, or vertices) and the relationships between those entities (also referred to as edges). The strength or nature of the relationships also carry significant meaning in graph databases.

Users can then traverse the graph structure by starting at a defined set of nodes or edges and travel across the graph, along defined relationship types or strengths, until they reach some defined condition. Results can be returned in the form of literals, lists, maps, or graph traversal paths.

Graph databases provide a set of query languages that contain syntax designed for traversing a graph structure, or matching a certain structural pattern.
### **Graph Model: Social Network**

| **Nós (Nodes)** | **Relações (Edges)** |
| :--- | :--- |
| Sam | Friend -> Annie |
| Annie | Friend -> Sam |
| Mac | Friend -> Jack |
| Jack | Friend -> Mac<br>Friend -> Harry<br>Friend -> Howard<br>Friend -> Doug<br>Friend -> Annie |
| Harry | Friend -> Jack |
| Howard | Friend -> Jack |
| Doug | Friend -> Jack |

### 5. Time series 
A time series database is designed to store and retrieve data records that are sequenced by time, which are sets of data points that are associeted with timestamps and stored in time sequence order. 

Time series database make it easy to measure how measurments or events change over time, for example, temperature readings from weather sensors or intraday stock prices.

### **Time-Series Database Model**

| **Series** | **Timestamp** | **Measure Value** |
| :--- | :--- | :--- |
| **Series 1**<br>Dimension Region: us-west<br>Dimension Host: Server1<br>Measure name: CPU | 2019-02-18 8:01 PST<br>2019-02-18 8:02 PST | 55%<br>65% |
| **Series 2**<br>Region: us-east<br>Host: Server2<br>Measure name: CPU | 2019-02-18 8:01 PST | 61% |
| **Series 3**<br>Region: us-west-1<br>Host: Server1<br>NIC: 011031AB12<br>Measure name: CPU | 2018-04-18 8:01 PST | 100 |

### Extra: Search-engine databases
Are specialized software tools or components that help users search and retrieve data stored within a database in a high quality, rapid, and cost-effective manner. These databases  are highly optimized for keyword queries and typically offer specialized methods such as full-text search, complex search expressions, and ranking of search results.

| Index | Schema | | | |
| :--- | :--- | :--- | :--- | :--- |
| Id | Title | Release_year | Rating | Genre |
| 1002 | Star Wars: Episode V The Empire Strikes Back | 1980 | 8.7 | Action |
| 1003 | The Godfather | 1972 | 9.2 | Drama |
| 1004 | Mission Impossible: 2 | 2000 | 6.1 | Action |
| 1005 | Alive | 2020 | 6.2 | Action |

**When to use search-engine database**
- that require powerful queries and aggregation
- that need to suport full-text searches
- that need to support distributed search functionality for high scalability
- that require secondary indexing
- **For geo-spatial searches:** If your application involves location-based data, such as maps, geolocation services, or geospatial analysis, a satabase search engine can provide geospatial indexing and search capabilities. This allow you to perform spatial queries, proximity searches, and analyze data based on geographical attributes. It is expecially valuable for applications that need to find nearby locations, calculate distances, or display geospatial data effectively.
- For ranking and grouping of search results

**Use cases for search-engine databases** 
- Full-text search
- Vector search
- Filter and aggregate
- Logging and analytics
- Time-series data such as metrics and application events
- Metric analysis
- Analyzing large volumes of data scraped from the web


### MongoDB

Verify status of MongoDB service:
```
sudo systemctl status mongod
```

Start MongoDB service:
```
sudo systemctl start mongod
```
Stop MongoDB service:
```
sudo systemctl stop mongod
```