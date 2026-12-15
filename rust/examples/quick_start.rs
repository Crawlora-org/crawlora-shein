use crawlora_shein::{Client, ModelSheinCountriesResponseDoc, SheinCountriesParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.shein.countries(Default::default()).await?;
    let data: ModelSheinCountriesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
