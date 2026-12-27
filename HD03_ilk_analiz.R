args <- commandArgs(trailingOnly = TRUE)
data_dir <- if (length(args) >= 1L) args[[1L]] else "."
input_file <- file.path(data_dir, "fiyatlama_senaryolari.csv")

scenarios <- read.csv(
  input_file,
  sep = ";",
  dec = ".",
  fileEncoding = "UTF-8-BOM",
  stringsAsFactors = FALSE,
  check.names = FALSE
)

required_columns <- c(
  "senaryo_id",
  "agirlik",
  "reasurans_oncesi_net_kayip_tl"
)
missing_columns <- setdiff(required_columns, names(scenarios))
if (length(missing_columns) > 0L) {
  stop(
    "Gerekli alanlar eksik: ",
    paste(missing_columns, collapse = ", "),
    call. = FALSE
  )
}
if (nrow(scenarios) != 400L || anyDuplicated(scenarios$senaryo_id)) {
  stop("Fiyatlama havuzunda 400 benzersiz senaryo bekleniyor.", call. = FALSE)
}

weights <- as.numeric(scenarios$agirlik)
losses <- as.numeric(scenarios$reasurans_oncesi_net_kayip_tl)
if (anyNA(weights) || anyNA(losses) || any(losses < 0)) {
  stop("Senaryo ağırlığı veya net kayıp alanında geçersiz değer var.", call. = FALSE)
}
if (abs(sum(weights) - 1) > 1e-8) {
  stop("Senaryo ağırlıklarının toplamı 1 olmalıdır.", call. = FALSE)
}

order_desc <- order(losses, decreasing = TRUE)
tail_count <- ceiling(0.01 * length(losses))
financing_limit <- 140000000
exceedances <- losses > financing_limit

summary <- data.frame(
  senaryo_sayisi = length(losses),
  beklenen_net_kayip_tl = sum(weights * losses),
  medyan_net_kayip_tl = unname(quantile(losses, 0.50, type = 1)),
  p95_net_kayip_tl = unname(quantile(losses, 0.95, type = 1)),
  p99_net_kayip_tl = unname(quantile(losses, 0.99, type = 1)),
  azami_net_kayip_tl = max(losses),
  en_yuksek_yuzde_1_ortalama_tl = mean(losses[order_desc[seq_len(tail_count)]]),
  finansman_asim_adedi = sum(exceedances),
  finansman_asim_olasiligi = sum(weights[exceedances]),
  check.names = FALSE
)

print(summary, row.names = FALSE)
