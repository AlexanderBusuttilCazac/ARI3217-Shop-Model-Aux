import logging

logger = logging.getLogger(__name__)


def add_vat(df, rate):
	out = df.copy()
	out["price"] = out["price"] * (1 + rate)
	logger.info("Added VAT at rate %s to %d rows", rate, len(out))
	return out
