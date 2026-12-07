from typing import List, Unpack

from boxfab.api import handle_api_exception
from boxfab.api.client.api.templates import get_v2_templates
from boxfab.api.client.models import Error
from boxfab.api.client.types import UNSET
from boxfab.api.client_async import get_api_client
from boxfab.connection_config import ApiParams, ConnectionConfig, merge_api_params
from boxfab.exceptions import TemplateException
from boxfab.paginator import PaginatorBase
from boxfab.template.types import TemplateInfo


class AsyncTemplatePaginator(PaginatorBase[TemplateInfo, ApiParams]):
    """
    Paginator for listing templates.

    Example:
    ```python
    paginator = AsyncTemplate.list()

    while paginator.has_next:
        templates = await paginator.next_items()
        print(templates)
    ```
    """

    async def next_items(self, **opts: Unpack[ApiParams]) -> List[TemplateInfo]:
        """
        Returns the next page of templates.

        Call this method only if `has_next` is `True`, otherwise it will raise an exception.

        :param opts: Per-call connection options (e.g. `api_key`, `domain`,
            `headers`, `request_timeout`). When provided, this call uses these
            options instead of the ones the paginator was constructed with.

        :return: List of templates.
        """
        if not self.has_next:
            raise Exception("No more items to fetch")

        config = ConnectionConfig(**merge_api_params(self._opts, opts))
        api_client = get_api_client(config)
        res = await get_v2_templates.asyncio_detailed(
            client=api_client,
            limit=self.limit if self.limit else UNSET,
            next_token=self._next_token if self._next_token else UNSET,
        )

        if res.status_code >= 300:
            raise handle_api_exception(res, TemplateException)

        self._update_pagination(res.headers)

        if res.parsed is None:
            return []

        if isinstance(res.parsed, Error):
            raise TemplateException(f"{res.parsed.message}: Request failed")

        return [TemplateInfo._from_model(template) for template in res.parsed]
